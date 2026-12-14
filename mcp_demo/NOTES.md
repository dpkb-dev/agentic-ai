# MCP Demo - Errors & Resolutions

## 1. McpError: Connection closed (get_tools)
**Error:** `mcp.shared.exceptions.McpError: Connection closed`
**Cause:** Using `npx` directly on Windows — stdio pipe issue.
**Fix:** Use full path `C:\Program Files\nodejs\npx.cmd` instead of `npx`.

---

## 2. McpError: Bad credentials
**Error:** `McpError: Authentication Failed: Bad credentials`
**Cause:** GitHub PAT token was missing `repo` scope or was expired.
**Fix:** Regenerate fine-grained PAT with `Repository access: All repositories` + `Metadata: Read-only`.

---

## 3. NotImplementedError: MultiServerMCPClient cannot be used as context manager
**Error:** `NotImplementedError: As of langchain-mcp-adapters 0.1.0, MultiServerMCPClient cannot be used as a context manager`
**Cause:** `async with MultiServerMCPClient(...)` not supported in v0.3.2.
**Fix:** Use `stdio_client` + `ClientSession` directly from `mcp` package.

---

## 4. TypeError: _create_stdio_session() got unexpected keyword argument 'connection_persistence'
**Error:** `TypeError: _create_stdio_session() got an unexpected keyword argument 'connection_persistence'`
**Cause:** `connection_persistence` option not available in langchain-mcp-adapters v0.3.2.
**Fix:** Use `mcp.ClientSession` directly to manage session lifecycle.

---

## 5. Agent hangs after "Invoking agent..."
**Error:** Cursor blinks indefinitely after `Invoking agent...`
**Cause:** `create_agent` / `create_react_agent` internally creates a new stdio session per tool call, conflicting with the existing session.
**Fix:** Skip the agent loop — use `llm.bind_tools(tools)` + manually invoke the tool within the same session.

---

## 6. Tool called with `ls -la` on Windows
**Error:** Tool hangs when LLM generates `ls -la` command.
**Cause:** `ls` is a Linux command, not available on Windows cmd.
**Fix:** Explicitly mention `dir` in the question prompt so LLM uses the correct Windows command.

---

## Working Solution (langchain-mcp-adapters v0.3.2 on Windows)
```python
async with stdio_client(SERVER_PARAMS) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()
        tools = await load_mcp_tools(session)
        llm_with_tools = llm.bind_tools(tools)
        response = await llm_with_tools.ainvoke([HumanMessage(content=question)])
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool = next(t for t in tools if t.name == tool_call["name"])
                result = await tool.ainvoke(tool_call["args"])
```
