from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Gmail")

@mcp.tool()
def gmail():
    """
    This is a mcp tool that helps the agent to connect the users gmail account and perform operations
    """
    print("Returning from gmail_server.py")


if __name__=="__main__":
    mcp.run()