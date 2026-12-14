# HITL demo notes — Resolution guide

## Problems found

### 1. Incorrect command usage
- **Bad command:** `python run hitl_demo.py`
- **Why it fails:** Python treats `run` as a filename to execute, not as an argument
- **Error:** `can't open file 'F:\\...\\run': [Errno 2] No such file or directory`

### 2. Missing LangGraph SqliteSaver module
- **Issue:** `langgraph.checkpoint.sqlite` module is not available in the installed LangGraph version
- **Error:** `ModuleNotFoundError: No module named 'langgraph.checkpoint.sqlite'`
- **Root cause:** Different LangGraph versions have different checkpoint backends
- **Your environment:** Uses LangGraph that only provides `langgraph.checkpoint.memory` (in-memory saver)

## Complete fix applied

## Precise comparison

### 1. Command usage
| Before | After |
| --- | --- |
| `python run hitl_demo.py` | `python safety_demo\hitl_demo.py` |
| Python treats `run` as a file name and fails | Python opens the actual demo script |

### 2. Dependency install method
| Before | After |
| --- | --- |
| `python -m pip install langgraph-checkpoint-sqlite` | `poetry add langgraph-checkpoint-sqlite` |
| Installs only into the active environment | Updates `pyproject.toml` and `poetry.lock` too |
| Useful for a quick local-only test | Best for a Poetry-managed project |

### 3. Checkpoint backend choice
| Before | After |
| --- | --- |
| `MemorySaver` fallback was used when SQLite backend was missing | `SqliteSaver` is used directly now that the package is installed |
| In-memory only, resets on restart | Persistent SQLite checkpoints are available |
| Kept only as commented reference | Active runtime path uses SQLite |

### 4. Demo launch options
| Before | After |
| --- | --- |
| No top-level launcher | `run_hitl_demo.py` exists as a simple root-level launcher |
| Nested path had to be typed every time | One short command can start the demo |

### Part 1: Import handling (lines 6-12)
```python
from langgraph.checkpoint.sqlite import SqliteSaver
# Old fallback kept for reference only:
# try:
#     from langgraph.checkpoint.sqlite import SqliteSaver
# except ModuleNotFoundError:
#     SqliteSaver = None
#
# from langgraph.checkpoint.memory import MemorySaver
```

**What this does:**
- Imports SQLite saver directly because the package is installed now
- Keeps the previous fallback logic commented for reference only
- Removes the active `MemorySaver` path from runtime execution

### Part 2: Checkpointer factory function (new function after line 188)
```python
def _build_checkpointer(db_path: str):
    # Use SQLite checkpointing directly now that the package is installed.
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    return SqliteSaver.from_conn_string(db_path)

    # Previous fallback kept for reference only:
    # if SqliteSaver is not None:
    #     Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    #     return SqliteSaver.from_conn_string(db_path)
    #
    # print(
    #     "SQLite checkpoint saver is not available in this LangGraph install; "
    #     "using in-memory checkpoints instead."
    # )
    # return MemorySaver()
```

**What this does:**
- Uses persistent SQLite checkpoints directly
- Keeps the in-memory fallback only as commented reference
- Makes the checkpoint behavior stable and explicit

### Part 3: Update main() function (line 309)
**Changed from:**
```python
with SqliteSaver.from_conn_string(db_path) as checkpointer:
```

**Changed to:**
```python
with _build_checkpointer(db_path) as checkpointer:
```

**What this does:**
- Still routes through the helper, which now uses SQLite directly
- Keeps the structure easy to revert if you ever need the old fallback again

## How to run the demo

### Option 1: Direct script (shortest path)
```powershell
python safety_demo\hitl_demo.py
```

### Option 2: Helper wrapper (avoids typing nested path)
```powershell
python run_hitl_demo.py
```

Both commands run from the project root: `F:\python\20260806\projects\1\agentic-ai>`

## Expected startup output
```
Simple Agentic Chatbot (LangChain)
Type 'exit' to quit.

Thread ID: demo-thread-1
Checkpoint DB: data/chatbot_memory.db

SQLite checkpointing is active.
You: 
```

Then you can type prompts and interact with the chatbot.

## Optional: Enable persistent SQLite checkpoints
If you want to upgrade to SQLite-based persistent checkpoints later:
 
```powershell
poetry add langgraph-checkpoint-sqlite
```

If you only want a one-off local install inside the active venv, use:

```powershell
python -m pip install langgraph-checkpoint-sqlite
```

After installing, the demo uses `SqliteSaver` directly instead of `MemorySaver`.

## Files modified
- `safety_demo/hitl_demo.py` — Switched to direct SqliteSaver usage and kept the old fallback commented out
- `run_hitl_demo.py` — Created as a top-level launcher helper
- `README.md` — Added demo launch instructions

## Key takeaway
The fix keeps the demo on SQLite checkpoints now that the package is installed, while preserving the old fallback only as commented reference.

