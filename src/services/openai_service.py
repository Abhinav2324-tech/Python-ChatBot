"""UC2 - Request text. UC7 - Translate OpenAI API and network errors."""

from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    OpenAI,
    PermissionDeniedError,
    RateLimitError,
)

from exceptions.chatbot_exceptions import APIRequestError


class OpenAIService:
    """Send instruction and message sequences to the configured model."""

    def __init__(self, api_key, model):
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.openai.com/v1",
            timeout=30.0,
            max_retries=0,
        )
        self.model = model

    def generate(self, instructions, messages):
        try:
            response = self.client.responses.create(
                model=self.model,
                instructions=instructions,
                input=messages,
                store=False,
                max_output_tokens=500,
            )
        except AuthenticationError:
            raise APIRequestError("OpenAI rejected the API key. Check OPENAI_API_KEY.") from None
        except APITimeoutError:
            raise APIRequestError("The OpenAI request timed out. Try again.") from None
        except APIConnectionError:
            raise APIRequestError("Could not connect to OpenAI. Check your connection.") from None
        except RateLimitError as error:
            if error.code in ("insufficient_quota", "billing_hard_limit_reached"):
                raise APIRequestError("OpenAI quota is exhausted. Check API billing.") from None
            raise APIRequestError("OpenAI rate limit reached. Wait and try again.") from None
        except APIStatusError as error:
            if error.code in ("model_not_found", "invalid_model") or error.param == "model":
                raise APIRequestError("Check OPENAI_MODEL and your access to that model.") from None
            if isinstance(error, PermissionDeniedError):
                raise APIRequestError("The API key lacks permission for this request.") from None
            raise APIRequestError("OpenAI could not complete the request.") from None
        except APIError:
            raise APIRequestError("OpenAI returned an unexpected API response.") from None

        answer = response.output_text.strip()
        if not answer:
            raise APIRequestError("OpenAI returned no text. Try rephrasing your question.")
        return answer
