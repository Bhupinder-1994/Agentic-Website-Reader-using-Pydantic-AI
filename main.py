import os
import asyncio
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStdio


# define the MCP server
mcp_fetch_server = MCPServerStdio(
    command="python",
    args=["-m", "mcp_server_fetch"]
)

# configure groq api key
os.environ["GROQ_API_KEY"] = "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"

# create the AI Agent
agent = Agent(
    model = "groq:llama-3.3-70b-versatile",
    mcp_servers=[mcp_fetch_server]
)

# main async function
async def main():
    async with agent.run_mcp_servers():
        result = await agent.run("extract the content and summarize it: https://www.dbs.ie/course/postgraduate/master-of-science-(msc)-in-data-analytics/")
        output = result.output
        return output

# run the main function
if __name__ == "__main__":
    output = asyncio.run(main())
    print(output)