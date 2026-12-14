from dotenv import load_dotenv
load_dotenv()
import asyncio
import os
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

async def run_agent():
    client = MultiServerMCPClient(
        {
            "github": {
                "command": "C:\\Program Files\\nodejs\\npx.cmd",
                "args": ["-y", "@modelcontextprotocol/server-github"],
                "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN},
                "transport": "stdio"
            }
        }
    )
    tools = await client.get_tools()
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    agent = create_agent(llm, tools)
    response = await agent.ainvoke({"messages": [{"role": "user", "content": "List all repositories in my GitHub account"}]})
    print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(run_agent())
