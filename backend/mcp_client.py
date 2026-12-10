import os
import sys
from langchain_mcp_adapters.client import MultiServerMCPClient

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

client = MultiServerMCPClient({
    "my_server": {
        "command": sys.executable,
        "args": ["-m", "mcp_server.server"],
        "transport": "stdio",
        "cwd": PROJECT_ROOT
    }
})


async def get_mcp_tools():
    tools = await client.get_tools()
    return tools