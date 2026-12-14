# Prompt Caching + Token Budget Demo (OpenAI)

Shows two cost controls against the real OpenAI API (`gpt-4o`):

1. **Prompt caching:** OpenAI automatically caches a long prefix that repeats across requests. Cached input tokens are billed at half price.
2. **Token budget:** a `TokenBudget` class works out the cost of each call and stops **before** sending a call that would cross the dollar limit.

## How the demo works

- Builds a long static prefix (system prompt + tool definitions + knowledge base), about 2,300 tokens.
- Sends 10 requests that share this prefix and differ only in the question.
- Prints a table per request: cache hit or miss, cached tokens, prompt tokens, output tokens, cost.
- Compares the real spend with what it would cost if every request had missed the cache.

## Run

From the project root:

```powershell
python caching_budget_demo\demo_openai.py
```

Needs `OPENAI_API_KEY`. One run costs a few cents.

## Result from a real run

| | Value |
|---|---|
| Cache hits | 8 of 10 requests |
| Actual spend | $0.0398 |
| Spend with no cache | $0.0599 |
| Saving | **33.6%** |

The full output and why 2 requests missed are in `notes.md`.

## What I learned

- Caching only discounts **input** tokens, never output, so the total saving is always lower than the per-request cache %
- OpenAI caching is opportunistic: there is no way to force or pre-check a hit
- Put the fixed part of the prompt first and the changing part last, so the prefix can be reused
- A budget check **before** each call is the only way to guarantee you never overspend
