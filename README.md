# Python-ChatBot

A command-line food-order assistant built with Python and the OpenAI Responses
API. Ask about a sample restaurant's food, ingredients, vegetarian choices, and
prices. Build a cart and confirm a demo order in the same session.

The sample menu is priced in INR. Cart changes, totals, and checkout run
locally. The chatbot can answer questions about the current cart and most
recent receipt. Demo orders stay in memory until you exit. They involve no
payment, delivery, or restaurant fulfillment.

## Setup

From the repository root in Git Bash, run these commands for a fresh setup.

```bash
python -m venv venv
./venv/Scripts/python.exe -m pip install -r requirements.txt
if [ ! -f .env ]; then cp .env.example .env; fi
```

Open `.env` and replace `your_api_key_here` with your OpenAI API key.
`OPENAI_MODEL` defaults to `gpt-5.4-mini` and can be set to another model
available to your OpenAI project. Shell environment variables take precedence
over `.env`. Git ignores `.env` and the virtual environment.

## Run the chatbot

In Git Bash, use:

```bash
./venv/Scripts/python.exe src/main.py
```

In PowerShell, use:

```powershell
.\venv\Scripts\python.exe src/main.py
```

Type a question such as `Which items are vegetarian?` or
`What comes in the Paneer Burger?`. You can then ask `How much is it?`
because the assistant retains up to six recent exchanges. Each API request
includes the sample menu. When applicable, it also includes the current cart
and the most recent receipt.

| Input | Action |
| --- | --- |
| `/menu` | Show the menu, prices, and item codes. |
| `add 2 burger` | Add two Paneer Burgers. The command accepts a menu code or full item name. |
| `remove 1 burger` | Remove one Paneer Burger. |
| `/cart` | Show quantities and the total in INR. |
| `/checkout` | Show the total and ask for confirmation. Type `yes` to place the demo order. |
| `/order` | Show the last confirmed demo receipt. |
| `/clear` | Clear the AI conversation while keeping the cart and receipt. |
| `/exit` | End the session. |

You can browse the menu, edit the cart, and check out without an API call.
OpenAI is used for conversational answers. The assistant is instructed to
acknowledge details that the sample menu does not provide.

### Example order

```text
You: add 2 burger
Added 2 x Paneer Burger.
You: /checkout
2 x Paneer Burger - INR 398
Total: INR 398
Place this demo order? Type yes to confirm: yes
Demo order FOOD-001 placed.
2 x Paneer Burger - INR 398
Total: INR 398
```

## Project structure

```text
Python-ChatBot/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── src/
    ├── main.py
    ├── chatbot/
    │   ├── __init__.py
    │   ├── chatbot.py
    │   └── config.py
    ├── exceptions/
    │   ├── __init__.py
    │   └── chatbot_exceptions.py
    ├── prompts/
    │   ├── __init__.py
    │   └── food_order.py
    ├── services/
    │   ├── __init__.py
    │   ├── chatbot_service.py
    │   ├── openai_service.py
    │   └── order_service.py
    └── utils/
        ├── __init__.py
        ├── conversation_history.py
        └── menu.py
```

## Food-order use cases

The retained feature branches cover the shared setup and OpenAI integration,
plus the three food-order use cases. Comments and module docstrings identify
the corresponding use cases in the source.

| Use case | Feature branch | Scope |
| --- | --- | --- |
| UC1 | `feature/uc-1-food-assistant-setup` | Project structure, dependencies, and environment configuration |
| UC2 | `feature/uc-2-food-assistant-api` | OpenAI client and request handling |
| UC8 | `feature/uc-8-food-menu-and-context` | Sample menu, restaurant instructions, and contextual food Q&A |
| UC9 | `feature/uc-9-order-cart` | Item and quantity validation, cart totals, and cart-aware answers |
| UC10 | `feature/uc-10-order-checkout` | Confirmed demo checkout, receipts, and order-aware answers |

Feature work was pushed before merging with `--no-ff`. The setup and API
branches were renamed to reflect their role in the food assistant. Commits
use `[Abhinav]: short description`. README updates go directly to `main`.

## References

- [OpenAI API developer quickstart](https://developers.openai.com/api/docs/quickstart)
