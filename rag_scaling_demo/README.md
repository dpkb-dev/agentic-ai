# RAG at Scale Demo (metadata filtering and multi-tenancy)

Basic RAG works on one small document set. A real company has many teams, many document types and private data. These two demos show the two fixes you need, using Chroma.

**Scenario for both:** "DevBot", an internal assistant over runbooks, architecture decision records (ADRs), postmortems and API docs from many teams.

## Files

| File | Problem | Fix shown |
|---|---|---|
| `metadata_filtering.py` | Vector search alone cannot do "only SRE runbooks" or "only docs from 2025 on" | Store fields (team, doc_type, year, confidentiality) with each chunk and pass a `where` filter to Chroma |
| `multi_tenancy.py` | A checkout-team engineer must never see the payments team's incident reports | Two designs side by side: one shared collection with a tenant filter, and one collection per tenant |

## Run

From the project root:

```powershell
python rag_scaling_demo\metadata_filtering.py
python rag_scaling_demo\multi_tenancy.py
```

No API key needed. Both use Chroma's built-in embeddings.

## Shared collection vs. collection per tenant

| | Shared + filter | Collection per tenant |
|---|---|---|
| Isolation | Depends on every query having the right filter | Built in: a query cannot reach another tenant's data |
| Cost | One index | Many indexes |
| Risk | One missing filter leaks data | Harder to manage at large tenant counts |

## What I learned

- Metadata filters narrow the search **before** similarity ranking, so results are both relevant and allowed
- Tenant isolation is a security decision, not just a relevance one
