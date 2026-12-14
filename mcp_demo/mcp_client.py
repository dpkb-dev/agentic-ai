from dotenv import load_dotenv
load_dotenv()
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage


SERVER_PARAMS = StdioServerParameters(
    command=r"F:\python\20260806\projects\1\agentic-ai\.venv\Scripts\python",
    args=[r"F:\python\20260806\projects\1\agentic-ai\mcp_demo\terminal_cmd_runner_mcp.py"],
)


async def run_agent():
    print("Starting MCP client...")
    async with stdio_client(SERVER_PARAMS) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Getting tools...")
            tools = await load_mcp_tools(session)
            print(f"Tools loaded: {[t.name for t in tools]}")

            # Step 1: Ask LLM which tool to call
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, timeout=30)
            llm_with_tools = llm.bind_tools(tools)
            print("Calling LLM...")
            question = "run the 'dir' command to list all files in the present directory."
            print("Sending request to OpenAI...")
            response = await llm_with_tools.ainvoke([HumanMessage(content=question)])
            print(f"LLM response received: {response.content}")

            # Step 2: If LLM wants to call a tool, execute it
            if response.tool_calls:
                for tool_call in response.tool_calls:
                    tool = next(t for t in tools if t.name == tool_call["name"])
                    print(f"Calling tool: {tool_call['name']} with {tool_call['args']}")
                    result = await tool.ainvoke(tool_call["args"])
                    print(f"Tool result:\n{result}")


if __name__ == "__main__":
    asyncio.run(run_agent())
