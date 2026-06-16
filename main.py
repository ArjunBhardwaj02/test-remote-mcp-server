from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a: int , b: int) ->int:
    """Add two Numbers
        Args:
        a:first number
        b: second number

        returns: The sum of a and b
    """
    return a + b

#tool to generate random number
@mcp.tool
def random_number(min_val:int = 1, max_val: int  = 100)->int:
    """Generate a Random number within a range.
        Args:
        min_val : Minimum value(Default :1)
        max_val: Maximum value(Default: 100)

        returns: A random integer between min_val and max_val
    """
    return random.randint(min_val,max_val)

#Resources: server information
@mcp.resource("info://server")
def server_info()->str:
    """Get information about the server"""
    info = {
        "name":"Simple Calculator Server",
        "version":"1.0.0",
        "description":"A basic MCP server with Math tools",
        "tools": ['add','random_number'],
        'author':"Arjun Bhardwaj"
    }
    return json.dumps(info,indent=2)

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port = 8000)
