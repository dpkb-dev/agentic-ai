# RAG Demo (Retrieval-Augmented Generation over a codebase)

`1_semanticrag.py` answers questions about a codebase. It indexes the code in a vector DB and gives the agent a search tool, so answers come from the real code instead of the model's memory.

## How it works

| Step | What happens |
|---|---|
| Load | Reads every `*.py` file under the repo (default: `../sample_project`) |
| Chunk | Splits code with a Python-aware splitter (`Language.PYTHON`, overlap 32) |
| Embed | Hugging Face `all-MiniLM-L6-v2` (runs locally) |
| Store | Chroma vector DB |
| Retrieve | The retriever is wrapped as a tool, `search_codebase` |
| Generate | A `gpt-4o-mini` agent (temperature 0) calls the tool, then answers |

`ToolCallLimitMiddleware` lets the agent search only once per question, so it cannot loop on the tool.

## Run

From the project root:

```powershell
python rag\1_semanticrag.py
python rag\1_semanticrag.py --repo <path-to-any-python-repo>
```

Then type a question, for example: `How does BillingService handle plan tiers?`

## Needs

- `OPENAI_API_KEY` (system environment variable)
- First run downloads the embedding model from Hugging Face. Set `HF_TOKEN` to avoid rate limits.

## What I learned

- A code-aware splitter keeps functions together, which gives better chunks than a plain character split
- Giving the retriever to the agent as a **tool** lets the model decide when to search (agentic RAG)
- Limiting tool calls is a simple guard against an agent that keeps searching
