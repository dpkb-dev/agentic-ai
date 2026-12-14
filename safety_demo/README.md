# Safety Demo (guardrails and human-in-the-loop)

Two ways to make an agent safe, both built as LangChain agent **middleware**: code that runs around every model or tool call.

## 1. Guardrails: `guardrail_demo.py`

Middleware runs in this order on every turn:

| Middleware | Type | What it does |
|---|---|---|
| `ContentFilterMiddleware` | Rule-based, before the agent | Stops banned topics (hack, exploit, malware, ransomware) |
| `PIIMiddleware("email")` | Redact | Replaces emails with `[REDACTED_EMAIL]` |
| `PIIMiddleware("credit_card")` | Mask | Partly hides card numbers |
| `PIIMiddleware("api_key_share" / "password_share")` | Redact | Hides keys and passwords the user types |
| `PIIMiddleware("openai_api_key")` | Block | Stops the request if it contains an `sk-...` key |
| `SafetyGuardrailMiddleware` | Model-based, after the agent | A second LLM call judges the answer SAFE / UNSAFE and replaces unsafe answers |

The demo prints sample prompts to try: redact an email, mask a card, block a key, block a topic.

## 2. Human-in-the-loop: `hitl_demo.py`

The agent has file tools (list, read, write, update, delete) and a terminal tool. `HumanInTheLoopMiddleware` **pauses the agent** (an interrupt) before a risky action, such as a command containing `rm`, `del`, `format` or `shutdown`. You then approve, edit or reject it. File tools stay inside the workspace folder.

The conversation state is saved with a SQLite checkpointer, so a paused run can continue.

## Run

From the project root:

```powershell
python safety_demo\guardrail_demo.py
python run_hitl_demo.py
```

## Needs

- `OPENAI_API_KEY` (system environment variable)
- Optional in `.env`: `OPENAI_MODEL`, `SQLITE_CHECKPOINT_PATH`, `CHAT_THREAD_ID`

`NOTES.md` lists the problems I hit (wrong run command, missing SQLite checkpoint package) and the fixes.

## What I learned

- Safety is a layer around the model, not a sentence in the prompt
- Use cheap rule-based checks first, and a model-based check last for what rules cannot catch
- Redact, mask and block are different strategies for different data
- For destructive actions, a human approval step is the simplest strong guard
