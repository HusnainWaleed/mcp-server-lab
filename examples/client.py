"""Launch a local server and exercise MCP discovery and invocation."""
import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def demo():
    root = Path(__file__).resolve().parents[1]
    params = StdioServerParameters(command=sys.executable, args=['-m', 'src.server'], cwd=str(root))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert {'get_runbook', 'list_runbooks'} <= {t.name for t in tools.tools}
            result = await session.call_tool('get_runbook', {'topic': 'image_pull'})
            assert not result.isError
            assert any('registry' in getattr(item, 'text', '') for item in result.content)
            invalid = await session.call_tool('get_runbook', {'topic': 'unknown'})
            assert invalid.isError
            print(json.dumps({'tools': [t.name for t in tools.tools],
                              'result': [getattr(c, 'text', '') for c in result.content],
                              'unknown_topic_rejected': invalid.isError}, indent=2))


if __name__ == '__main__':
    asyncio.run(asyncio.wait_for(demo(), timeout=30))
