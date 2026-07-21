# Deskbot 🛎️

<p align="center">
  <img src="assets/screenshot.png" alt="Deskbot chat interface" width="600">
</p>

A customer-support chat agent for a fictional online store, built as a **hand-cranked Agent Loop** — no agent framework (no LangChain, no OpenAI Agents SDK). Just the OpenAI client and a `while` loop that lets the model call tools until it's ready to answer.

The point of the project is to understand what agent frameworks do *for* you by doing it *yourself*: tool definitions, the tool-calling loop, multi-tool dispatch, conversation memory, and guardrails.

## What it does

Deskbot chats with a customer and, to resolve a request, can chain **several tool calls in a single turn**. For example:

> "My order #A123 arrived damaged, I'd like a refund."

The agent looks up the order, sees it was delivered, issues the refund, and confirms — all in one turn, driven by the loop.

### Tools the agent can call

| Tool | What it does |
|------|--------------|
| `lookup_order(orderid)` | Returns status / date / items for an order |
| `check_inventory(productid)` | Returns the stock level for a product |
| `create_refund(order_id, reason)` | Refunds an order — **only if its status is `delivered`** |
| `notify_human(summary)` | Escalates to a human via a Pushover notification |
| `record_unknown_question(question)` | Logs a question the agent couldn't answer |

The "database" is a set of in-memory Python dictionaries in `deskbot_data.py` — no real database required.

## How the Agent Loop works

The core lives in `deskbot.py`:

1. Build the message list: `system prompt + conversation history + new user message`.
2. Call the model with the list of available `tools`.
3. **While** the model's `finish_reason == "tool_calls"`:
   - run every requested tool (`handle_tool_calls`),
   - append the assistant message **and** one `tool` result per `tool_call_id`,
   - call the model again.
4. When the model stops asking for tools, return its text reply.

A **loop guard** (`MAX_TOOL_ROUNDS`) caps how many tool rounds a single turn may take, so a misbehaving model can't loop forever or run up API cost.

## Project structure

```
deskbot/
├── deskbot.py       # Gradio app + the Agent Loop (chat function)
├── tools.py         # tool functions, their JSON schemas, and the dispatcher
├── context.py       # builds the system prompt (role + rules)
├── deskbot_data.py  # fake ORDERS and INVENTORY dictionaries
├── styles.py        # CSS/JS/examples for the Gradio UI
├── requirements.txt
├── .env.example     # copy to .env and add your keys
└── .gitignore
```

## Setup & run

### 1. Clone and enter the project
```bash
git clone https://github.com/<your-username>/deskbot.git
cd deskbot
```

### 2. Create a virtual environment and install dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate      # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add your keys
```bash
cp .env.example .env
```
Then edit `.env` and set your `OPENAI_API_KEY`. The Pushover keys are optional — without them, `notify_human` and `record_unknown_question` still run, they just won't send a push.

### 4. Run
```bash
python deskbot.py
```
Gradio prints a local URL (e.g. `http://127.0.0.1:7860`) — open it in your browser and start chatting.

## Try these

| Ask | Expected behavior |
|-----|-------------------|
| "What's the status of order #A123?" | One tool call → order details |
| "Order #A123 came broken, refund me." | A chain: lookup → refund → confirm |
| "Refund order #Z999." | Graceful "order doesn't exist" (no crash) |
| "Do you sell blue widgets, and refund my order #A123?" | Two different tools in one turn |
| "What's your CEO's home address?" | Records the unknown question, admits it doesn't know |

## Notes

- The model is set via `MODEL_NAME` in `deskbot.py`.
- Refunds mutate the in-memory `ORDERS` dict for the session — restart the app to reset the data.
- Built while following the *Agent Loops* material in the "AI Engineer" foundations course.
