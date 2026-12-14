from dotenv import load_dotenv
load_dotenv()
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


SERVER_PARAMS = StdioServerParameters(
    command=r"C:\Program Files\nodejs\npx.cmd",
    args=["-y", "@playwright/mcp@latest"],
)


async def run_agent():
    print("Starting Playwright MCP client...")
    async with stdio_client(SERVER_PARAMS) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Getting tools...")
            tools = await load_mcp_tools(session)
            print(f"Tools loaded: {[t.name for t in tools]}")

            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, timeout=60)
            llm_with_tools = llm.bind_tools(tools)

            question = "Go to https://google.com, search for 'Model Context Protocol', and summarize the top result"
            print("Calling LLM...")
            messages = [HumanMessage(content=question)]
            max_iterations = 10
            for _ in range(max_iterations):
                response = await llm_with_tools.ainvoke(messages)
                if not response.tool_calls:
                    print(response.content)
                    break
                for tool_call in response.tool_calls:
                    tool = next(t for t in tools if t.name == tool_call["name"])
                    print(f"Calling tool: {tool_call['name']}")
                    result = await tool.ainvoke(tool_call["args"])
                    messages.append(response)
                    from langchain_core.messages import ToolMessage
                    messages.append(ToolMessage(content=str(result), tool_call_id=tool_call["id"]))


if __name__ == "__main__":
    asyncio.run(run_agent())
