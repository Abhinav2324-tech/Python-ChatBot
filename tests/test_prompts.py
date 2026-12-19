"""Test prompts, session state, and the API boundary without network calls."""

import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import main
from chatbot.chatbot import create_chatbot
from exceptions.chatbot_exceptions import APIRequestError, ConfigurationError, InputError
from prompts.demonstration import QUESTION, run_demonstration
from services.chatbot_service import ChatbotService
from services.openai_service import OpenAIService
from utils.conversation_history import ConversationHistory


class PromptTests(unittest.TestCase):
    def setUp(self):
        self.bot = ChatbotService(Mock())

    def test_prompt_construction_and_example_counts(self):
        zero_instructions, zero = self.bot.build_prompt(QUESTION, "zero")
        self.assertEqual(zero, [{"role": "user", "content": QUESTION}])
        one_instructions, one = self.bot.build_prompt(QUESTION, "one")
        few_instructions, few = self.bot.build_prompt(QUESTION, "few")
        for count, instructions, messages in (
            (1, one_instructions, one),
            (3, few_instructions, few),
        ):
            with self.subTest(count=count):
                self.assertEqual(instructions, zero_instructions)
                self.assertEqual(
                    [message["role"] for message in messages],
                    ["user", "assistant"] * count + ["user"],
                )
                self.assertEqual(messages[-1], zero[-1])
        self.assertEqual(few[:2], one[:2])

    def test_empty_input_is_rejected_without_an_api_request(self):
        for method in (self.bot.answer, self.bot.chat):
            with self.assertRaises(InputError):
                method(" \t ")
        self.bot.openai_service.generate.assert_not_called()

    def test_demonstration_uses_three_independent_calls(self):
        self.bot.openai_service.generate.return_value = "Mocked demo answer."
        self.bot.history.add_turn("Old question", "Old answer")
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(run_demonstration(self.bot), 0)
        calls = self.bot.openai_service.generate.call_args_list
        self.assertEqual([len(call.args[1]) for call in calls], [1, 3, 7])
        self.assertEqual(output.getvalue().count("API response: Mocked demo answer."), 3)


class ConversationTests(unittest.TestCase):
    def test_history_keeps_complete_recent_turns(self):
        history = ConversationHistory(max_turns=2)
        for number in range(3):
            history.add_turn(f"Question {number}", f"Answer {number}")
        self.assertEqual(
            history.messages(),
            [
                {"role": "user", "content": "Question 1"},
                {"role": "assistant", "content": "Answer 1"},
                {"role": "user", "content": "Question 2"},
                {"role": "assistant", "content": "Answer 2"},
            ],
        )

    def test_follow_up_and_reset(self):
        api = Mock()
        api.generate.return_value = "Mocked reply"
        bot = ChatbotService(api)
        bot.chat("What is Python?")
        bot.chat("What are its advantages?")
        messages = api.generate.call_args.args[1]
        self.assertEqual(messages[0]["content"], "What is Python?")
        self.assertEqual(messages[1], {"role": "assistant", "content": "Mocked reply"})
        bot.set_context("The training begins at 9 AM.")
        bot.chat("Who is the trainer?")
        instructions, messages = api.generate.call_args.args
        self.assertIn("information is unavailable", instructions)
        self.assertEqual(len(messages), 1)
        self.assertEqual(
            json.loads(messages[0]["content"]),
            {
                "reference_context": "The training begins at 9 AM.",
                "question": "Who is the trainer?",
            },
        )
        bot.clear_conversation()
        self.assertEqual(bot.history.messages(), [])
        self.assertEqual(bot.reference_context, "")

    def test_failed_request_does_not_add_a_turn(self):
        api = Mock()
        api.generate.side_effect = APIRequestError("Mocked failure")
        bot = ChatbotService(api)
        with self.assertRaises(APIRequestError):
            bot.chat("Question")
        self.assertEqual(bot.history.messages(), [])


class ConfigurationTests(unittest.TestCase):
    @patch("chatbot.chatbot.load_settings", return_value=("", "test-model"))
    def test_missing_key(self, settings):
        with self.assertRaisesRegex(ConfigurationError, "OPENAI_API_KEY"):
            create_chatbot()

    @patch("chatbot.chatbot.load_settings", return_value=("test-key", ""))
    def test_invalid_model_setting(self, settings):
        with self.assertRaisesRegex(ConfigurationError, "OPENAI_MODEL"):
            create_chatbot()


class OpenAIServiceTests(unittest.TestCase):
    def setUp(self):
        sdk = self.enterContext(patch("services.openai_service.OpenAI"))
        self.create = sdk.return_value.responses.create
        self.service = OpenAIService("test-key", "test-model")

    def test_extracts_text_from_mocked_response(self):
        self.create.return_value.output_text = " Mocked answer "
        messages = [{"role": "user", "content": QUESTION}]
        self.assertEqual(self.service.generate("Use simple language.", messages), "Mocked answer")
        self.create.assert_called_once_with(
            model="test-model",
            instructions="Use simple language.",
            input=messages,
            store=False,
            max_output_tokens=500,
        )

    def test_empty_api_response(self):
        self.create.return_value.output_text = " "
        with self.assertRaisesRegex(APIRequestError, "no text"):
            self.service.generate("Instructions", [])

    def test_connection_timeout_and_status_errors(self):
        request = Mock()
        response = Mock(request=request, status_code=400, headers={})
        for error, expected in (
            (AuthenticationError("private detail", response=response, body={}), "rejected"),
            (APITimeoutError(request=request), "timed out"),
            (APIConnectionError(request=request), "could not connect"),
            (RateLimitError("private detail", response=response, body={}), "rate limit"),
            (
                RateLimitError(
                    "private detail", response=response, body={"code": "insufficient_quota"}
                ),
                "quota",
            ),
            (
                APIStatusError(
                    "private detail", response=response, body={"code": "model_not_found"}
                ),
                "openai_model",
            ),
            (APIStatusError("private detail", response=response, body={}), "could not complete"),
        ):
            with self.subTest(expected=expected):
                self.create.side_effect = error
                with self.assertRaises(APIRequestError) as caught:
                    self.service.generate("Instructions", [])
                message = str(caught.exception).lower()
                self.assertIn(expected, message)
                self.assertNotIn("private detail", message)


class ConsoleTests(unittest.TestCase):
    def test_menu_recovers_after_invalid_choice_and_api_error(self):
        api = Mock()
        api.generate.side_effect = [APIRequestError("Try again."), "Mocked answer"]
        bot = ChatbotService(api)
        entries = ["bad", "1", "", "Question 1", "Question 2", "/back", "5"]
        output = io.StringIO()
        with (
            patch.object(main, "create_chatbot", return_value=bot),
            patch("builtins.input", side_effect=entries),
            redirect_stdout(output),
        ):
            self.assertEqual(main.main([]), 0)
        for expected in ("Choose an option", "Enter a question", "Try again.", "Mocked answer"):
            self.assertIn(expected, output.getvalue())
        self.assertEqual(api.generate.call_count, 2)
