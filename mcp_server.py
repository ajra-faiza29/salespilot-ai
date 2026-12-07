from mcp.server.fastmcp import FastMCP
from tools import research, roi, generate
mcp=FastMCP('SalesPilot')
for fn in (research, roi, generate): mcp.tool()(fn)
if __name__=='__main__': mcp.run(transport='stdio')
