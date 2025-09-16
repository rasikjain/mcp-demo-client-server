from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(locattion:str)->str:
    ''''
    Get the weather for the location
    '''
    return f"It is raining heavily in {locattion}"



if __name__ == "__main__":
    mcp.run(transport="streamable-http")
    

