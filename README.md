# Python-ChatBot

A command-line Python chatbot that uses the OpenAI Responses API to explain
programming concepts, answer follow-up questions, and respond using supplied
reference information.

## Objectives and tools

Compare zero-shot, one-shot, and few-shot prompting with the same question.
Practice writing clear instructions, providing examples, and preserving
conversation roles. The project uses Python 3, the OpenAI Python SDK,
`python-dotenv`, `unittest`, Git, and GitHub.

## Features

- Three independent prompting modes and a live comparison command.
- Context-aware chat with up to six recent complete exchanges in memory.
- Multiline reference context, conversation reset, and a configurable model.
- Recoverable errors shown as short console messages.

## Project structure

```text
Python-ChatBot/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── chatbot/
│   │   ├── __init__.py
│   │   ├── chatbot.py
│   │   └── config.py
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── chatbot_exceptions.py
│   ├── prompts/
│   │   ├── __init__.py
│   │   ├── demonstration.py
│   │   ├── few_shot.py
│   │   ├── one_shot.py
│   │   └── zero_shot.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── chatbot_service.py
│   │   └── openai_service.py
│   └── utils/
│       ├── __init__.py
│       └── conversation_history.py
└── tests/
    └── test_prompts.py
```

## Setup and run

Run these commands in PowerShell from the repository root. They use the
virtual environment's Python directly.

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path -LiteralPath '.env')) { Copy-Item '.env.example' '.env' }
```

Open `.env` and replace `your_api_key_here` with your OpenAI API key. Leave
`OPENAI_MODEL=gpt-5.4-mini` or set it to a Responses API model available to
your account. Environment variables set in the shell take precedence over
the file. Git ignores `.env` and `venv/`.

```powershell
.\venv\Scripts\python.exe src/main.py
```

Choose options 1–3 for independent prompting, 4 for context-aware chat,
or 5 to exit. Enter `/back` to return to the menu. While in context-aware
chat, enter `/context` to supply reference text on one or more lines, then
press Enter on a blank line. Setting new reference text starts a fresh
conversation. Enter `/clear` to reset both the recent turns and reference
text. The application keeps this session state in memory.

## Use cases and branching

| Use case | Branch | Implementation commit |
| --- | --- | --- |
| UC1 · Project setup | `feature/uc-1-project-setup` | `45d8427` |
| UC2 · Basic AI chatbot | `feature/uc-2-basic-chatbot` | `5134ede` |
| UC3 · Zero-shot prompting | `feature/uc-3-zero-shot` | `b09fa65` |
| UC4 · One-shot prompting | `feature/uc-4-one-shot` | `1d31b6f` |
| UC5 · Few-shot prompting | `feature/uc-5-few-shot` | `6c9332e` |
| UC6 · Context-aware conversation | `feature/uc-6-context-management` | `e01650a` |
| UC7 · Error handling and demonstrations | `feature/uc-7-chatbot-enhancement` | `fe9bc32` |

The initial `main` commit contained only this README. Each feature branch
started from the latest `main`, was pushed before merging, and was retained
after a `--no-ff` merge. README changes were committed directly to `main`.
Commit messages use `[Abhinav]: short description`.

## Live prompting comparison

```powershell
.\venv\Scripts\python.exe src/main.py --demo
```

The command makes three billable API requests. This run used
`gpt-5.4-mini`, the same instructions and question, and a 500-token output
cap for each request. Each request used a fresh input sequence with
`store=False`. The assistant messages in the inputs are the example
answers. The responses below came from the live API and can vary across runs.

**Instructions sent with each request**

```text
Explain programming concepts in simple, concise language. Use one or two sentences when possible. If you are unsure about a detail, say so.
```

### Zero-shot · 0 examples

The model relies on the shared instructions. In this run it also supplied
a code example.

```text
user: What is a function in Python?
```

**API response**

A function in Python is a reusable block of code that does one specific job. You define it with `def`, give it a name, and optionally pass in inputs called parameters.

Example:

```python
def greet(name):
    return f"Hello, {name}"
```

You can then use it like:

```python
print(greet("Alice"))
```

### One-shot · 1 example

The example illustrates the intended definition style. The model answered
in two sentences in this run.

```text
user: What is a variable?
assistant: A variable is a name that refers to a value.
user: What is a function in Python?
```

**API response**

A function in Python is a reusable block of code that performs a specific task. You can call it by name whenever you need it, often with inputs called arguments.

### Few-shot · 3 examples

The three examples reinforce the short definition format. The model gave
a similarly concise, two-sentence answer in this run.

```text
user: What is a variable?
assistant: A variable is a name that refers to a value.
user: What is a loop?
assistant: A loop repeats a block of instructions.
user: What is a list?
assistant: A list is an ordered collection of values.
user: What is a function in Python?
```

**API response**

A function is a reusable block of code that performs a task. You can call it with inputs, and it can return a result.

## Context-aware chat

This live exchange shows a follow-up resolved using earlier messages.

```text
You: What is Python? Answer in one short sentence.
Bot: Python is a versatile, high-level programming language used for many kinds of software development.
You: Can it be used for AI? Answer in one short sentence.
Bot: Yes, Python is widely used for AI because it has powerful libraries and tools for machine learning and data analysis.
```

### Answers based on reference context

The application puts the question and reference text in separate JSON fields.
The instructions ask the model to treat the reference text as data, answer
from it, and acknowledge missing facts. This can reduce hallucinations.

```text
Reference context: Training starts at 9 AM and ends at 5 PM.
You: When does training end, and who is the trainer?
Bot: Training ends at 5 PM. The trainer is not mentioned in the context.
```

## Error handling

The console reports missing or invalid credentials, invalid model settings,
empty questions, invalid menu choices, connection errors, timeouts, rate
limits, exhausted quota, and other API failures. Recoverable errors during
a chat return the user to the question prompt. The console displays safe
messages without raw API error details.

## Testing

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -v
```

All 12 automated tests passed on Python 3.13.3 with OpenAI SDK 2.54.0.
They cover prompt construction and example counts, bounded history and
reset, input and configuration validation, mocked responses and API
errors, and menu recovery. The test suite makes zero network calls.
Six live API requests also succeeded across the three prompting
demonstrations, two conversational turns, and one context-only question.

## References

- [ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)
- [OpenAI API developer quickstart](https://developers.openai.com/api/docs/quickstart)
- [Python REST API Client reference project](https://github.com/Abhinav2324-tech/python-REST-API)
