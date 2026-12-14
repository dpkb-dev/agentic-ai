# MCP Demo (Model Context Protocol)

MCP is a standard way for an AI app to discover and call tools that live in a separate process, an "MCP server". The app is the client. The server says "here are my tools", and the LLM decides when to call them.

## Files

| File | Role |
|---|---|
| `terminal_cmd_runner_mcp.py` | **My own MCP server**, built with `FastMCP`. It exposes two tools: `run_command` and `run_in_directory` |
| `mcp_client.py` | Starts that server over stdio, loads its tools, binds them to the LLM and runs the tool the model picks |
| `github_mcp_demo.py` | Agent that uses the official GitHub MCP server (`@modelcontextprotocol/server-github`) to list repositories |
| `mcp_playwright.py` | Agent that drives a browser through the Playwright MCP server (`@playwright/mcp`) |
| `mcp_playwright_ytb.py` | Fetches a YouTube transcript and summarizes it with the LLM |
| `NOTES.md` | Real errors I hit on Windows and how each was fixed |

## Flow

```
client starts server (stdio)
  -> list_tools          (server sends tool names + JSON schemas)
  -> LLM gets the tool schemas with the question
  -> LLM returns a tool call
  -> client calls the tool on the server
  -> result goes back to the LLM for the final answer
```

## Run

From the project root:

```powershell
python mcp_demo\mcp_client.py
python mcp_demo\github_mcp_demo.py
python mcp_demo\mcp_playwright.py
```

## Needs

- `OPENAI_API_KEY` (system environment variable)
- `GITHUB_TOKEN` in `.env` for the GitHub demo
- Node.js (`npx`) for the GitHub and Playwright MCP servers

## Notes

- `mcp_client.py` uses absolute Windows paths for the venv Python and the server script. Change them to your own paths.
- On Windows, call `npx.cmd` by its full path. Plain `npx` broke the stdio pipe (see `NOTES.md`).
- The terminal server runs real shell commands. Use it only on your own machine.

## What I learned

- MCP separates **who has the tools** (the server) from **who decides to use them** (the LLM in the client)
- Any app that speaks MCP can reuse the same server; the tools do not need to be rewritten per app
