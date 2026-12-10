from mcp.server.fastmcp import FastMCP
from backend.tools import get_weather, scrape_website, get_users

mcp = FastMCP("My AI Assistant")


@mcp.tool()
def weather_tool(city: str):
    """Get current weather for a city."""
    return get_weather(city)


@mcp.tool()
def website_tool(url: str):
    """Get title and text content from a website."""
    return scrape_website(url)


@mcp.tool()
def users_tool():
    """Retrieve user records from Supabase."""
    return get_users()


if __name__ == "__main__":
    mcp.run(transport="stdio")