import asyncio
import os
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from dotenv import load_dotenv

load_dotenv()

async def get_server_params():
    """Get server parameters for currency server"""
    return StdioServerParameters(
        command="python",
        args=[os.path.abspath("currency_server.py")],
    )

async def process_currency_query(query: str):
    """Process a currency query using create_react_agent"""
    server_params = await get_server_params()
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Get tools
            tools = await load_mcp_tools(session)
            print(f"🔧 Available tools: {[tool.name for tool in tools]}")
            
            # Create and run the agent
            agent = create_react_agent("openai:gpt-4o-mini", tools)
            response = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
            
            # Extract final response
            return response["messages"][-1].content

async def main():
    """Example usage with proper MCP client"""
    test_queries = [
        "What's the current USD to EUR exchange rate?",
        "Convert 1000 USD to JPY", 
        "List 5 supported currencies",
        "Convert 500 GBP to CAD and show me the exchange rate"
    ]
    
    for query in test_queries:
        print(f"\n🔹 Query: {query}")
        response = await process_currency_query(query)
        print(f"💱 Response: {response}")

if __name__ == "__main__":
    asyncio.run(main())