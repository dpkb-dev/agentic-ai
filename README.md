# Agentic AI Concept Demos

Small, runnable Python demos of the building blocks behind production AI agents. Each folder is one concept with its own README.

| Folder | Concept |
|---|---|
| [`mcp_demo/`](mcp_demo/) | MCP: my own MCP server, plus agents using the GitHub and Playwright MCP servers |
| [`rag/`](rag/) | RAG over a codebase, with the retriever as an agent tool |
| [`rag_scaling_demo/`](rag_scaling_demo/) | RAG at scale: metadata filtering and multi-tenancy |
| [`safety_demo/`](safety_demo/) | Guardrails (PII redaction, content and safety filters) and human-in-the-loop approval |
| [`semantic_caching_test/`](semantic_caching_test/) | Semantic cache in Redis that skips the LLM for similar questions |
| [`caching_budget_demo/`](caching_budget_demo/) | OpenAI prompt caching and a hard dollar budget |
| [`sample_project/`](sample_project/) | Fake codebase that the RAG demo indexes |
| [`try_test/`](try_test/) | Binary search in Python and Java, with unit tests |

## Tech stack

Python 3.12+, Poetry, LangChain 1.x, LangGraph, OpenAI, Hugging Face embeddings, Chroma, Redis + RedisVL, MCP Python SDK.

## Setup

```powershell
poetry install
```

- `OPENAI_API_KEY` is read from the system environment variable.
- Other settings go in a `.env` file in the project root (git-ignored). `.env.example` lists the variable names.
- Run every demo from the project root, for example `python rag\1_semanticrag.py`.
