(.venv) PS F:\python\20260806\projects\1\agentic-ai> (.venv) PS F:\python\20260806\projects\1\agentic-ai> 
                                                     python caching_budget_demo\demo_openai.py
Static prefix (system prompt + tool defs + KB, sent on every request): ~2281 tokens
Budget: $2.00  |  model: gpt-4o

prompt = total input tokens sent | cached = of those, how many hit the cache (billed cheaper) | output = tokens in the reply

 # | cache | cached | prompt | %cache | output |      cost
----------------------------------------------------------
 1 |  miss |      0 |   2300 |    0% |     18 |   $0.0059
 2 |   hit |   1920 |   2304 |   83% |     31 |   $0.0037
 3 |  miss |      0 |   2300 |    0% |     16 |   $0.0059
 4 |   hit |   2048 |   2300 |   89% |     36 |   $0.0036
 5 |   hit |   2048 |   2299 |   89% |     15 |   $0.0033
 6 |   hit |   1920 |   2300 |   83% |     18 |   $0.0035
 7 |   hit |   2048 |   2299 |   89% |     23 |   $0.0034
 8 |   hit |   2048 |   2299 |   89% |     20 |   $0.0034
 9 |   hit |   2048 |   2304 |   89% |     53 |   $0.0037
10 |   hit |   2048 |   2302 |   89% |     13 |   $0.0033

Cache hit rate: 8/10 requests
Where the actual spend went:
  input, cached:    16,128 tok @ $1.25 / 1M = $0.0202   (this is what caching made cheaper)
  input, uncached:   6,879 tok @ $2.50 / 1M = $0.0172   (cold-start miss + non-cached remainder)
  output:              243 tok @ $10.00 / 1M = $0.0024   (never eligible for caching, at any hit rate)

Actual spend (with caching):      $0.0398
Spend if every request had missed: $0.0599  (same tokens, all billed at the full input rate)
Savings from caching:             $0.0202  (33.6% cheaper)

Note: caching only discounts input tokens ($2.50 -> $1.25 per 1M), not output — so overall savings will always trail the %cached 
seen per-request. Unlike Claude, every 'hit' above was also opportunistic: OpenAI gives no way to guarantee or pre-verify a cache 
hit before sending.

## Why there were 2 misses in the run

The output does **not** mean the code is wrong. OpenAI caching is **opportunistic**, not a guaranteed local cache.

### What the run shows
- **Request 1 = miss** because the shared prefix was not warmed yet.
- **Request 2 = hit** because OpenAI reused the prefix.
- **Request 3 = miss** again because cache reuse is not guaranteed on every call.
- **Later requests = mostly hits** once the prefix stayed warm again.

### Correct interpretation
- If the **static prefix stays identical**, later requests will **usually** hit after warm-up.
- If the **prefix changes**, misses can happen again.
- Even with the same prefix, OpenAI can still return a miss sometimes because cache reuse is **not deterministic**.

### Short summary
> First request is usually a miss, later requests may hit, but occasional misses can still happen because OpenAI does not guarantee cache reuse.

