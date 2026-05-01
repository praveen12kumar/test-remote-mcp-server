from fastmcp import FastMCP
import random
import json


# create the fastmcp server instance
mcp = FastMCP()

@mcp.tool()
def get_random_number():
    """Get a random number between 1 and 100."""
    return random.randint(1, 100)

@mcp.tool() 
def add(num1: int, num2: int):
    """Add two numbers."""
    return num1 + num2  

@mcp.tool() 
def substract(num1: int, num2: int):
    """Substract two numbers."""
    return num1 - num2

@mcp.tool() 
def multiply(num1: int, num2: int):
    """Multiply two numbers."""
    return num1 * num2 

@mcp.tool() 
def divide(num1: int, num2: int):
    """Divide two numbers."""
    return num1 / num2



@mcp.resource("info://server")
def server_info()->str:
    """Get the information about the server."""
    info ={
        "name":"Simple Calculator",
        "version":"1.0",
        "description":"A simple calculator server",
        "tools": ["get_random_number","add","substract","multiply","divide"],
        "author":"Praveen Kumar"
    }
    return json.dumps(info)


# start the server 




def main():
    mcp.run(transport='http', host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
