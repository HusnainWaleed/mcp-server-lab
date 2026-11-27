"""Real MCP server over stdio; stdout is reserved for the protocol."""
from mcp.server.fastmcp import FastMCP
from src.runbooks import get_runbook, list_runbooks

mcp = FastMCP('Operations Runbook Lab')
mcp.tool()(list_runbooks)
mcp.tool()(get_runbook)

if __name__ == '__main__':
    mcp.run(transport='stdio')
