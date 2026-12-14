# Semantic Caching Demo (Redis)

A normal cache only hits on the exact same text. A **semantic cache** hits on the same *meaning*: "How do I reset my password?" and "Steps to change my password" can share one answer. A hit skips the LLM call completely, so it saves both time and money.

## Files

| File | Role |
|---|---|
| `redis_cache_demo.py` | `RedisSemanticCache`: embeds the question (`text-embedding-3-small`), stores question, answer and vector in a RedisVL index (cosine) |
| `demo.py` | Puts the cache in front of a LangGraph agent: check cache first, call the LLM only on a miss, then store the answer |

## How a lookup works

1. Embed the new question.
2. Find the closest cached question in Redis.
3. Redis gives cosine **distance**; convert it to **similarity** = 1 - distance.
4. If similarity >= threshold, return the cached answer. Otherwise call the LLM and store the result with a TTL.

Entries can be grouped by **domain** and removed together with `invalidate_domain`, for example when the source data changes.

## Run

Start Redis (Redis Stack, for vector search), then from the project root:

```powershell
python semantic_caching_test\demo.py
```

## Settings (`.env`)

| Variable | Meaning | Default |
|---|---|---|
| `REDIS_URL` | Redis address | — |
| `SEMANTIC_CACHE_ENABLED` | Turn the cache on or off | — |
| `SEMANTIC_CACHE_THRESHOLD` | Minimum similarity for a hit | 0.80 in `demo.py` |
| `SEMANTIC_CACHE_TTL` | Seconds before an entry expires | 86400 |
| `SEMANTIC_CACHE_DOMAIN` | Group name for invalidation | — |

Needs `redis` and `redisvl` (`poetry add redis redisvl`) and `OPENAI_API_KEY`.

## What I learned

- The threshold is the key trade-off: too low gives wrong answers, too high gives few hits
- A TTL and domain invalidation stop the cache from serving stale answers
- Semantic caching saves the **whole** LLM call; prompt caching (see `caching_budget_demo/`) only makes the repeated prefix cheaper
