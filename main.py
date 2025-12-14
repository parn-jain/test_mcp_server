from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a: int, b: int)-> int:
    """Add two numners together"""
    return a+b
@mcp.tool
def generate_random(min_value:int = 1, max_val:int=100)-> int:
    return random.randint(min_value, max_val)

#Resource server information

@mcp.resource("info://server")
def server_info()-> str:
    """Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version" :"1.0.0",
        "description":"A basic MCP server with math tools",
        "author": "Parn Jain"
    }
    return json.dumps(info, indent=2)


#Start the server
if __name__=="__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
 