
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def run_tool(tool_name, arguments):

    async with streamablehttp_client(
        "http://127.0.0.1:8000/mcp"
    ) as (read_stream, write_stream, _):

        async with ClientSession(
            read_stream, write_stream
        ) as session:

            await session.initialize()

            return await session.call_tool(
                tool_name, arguments
            )

def test_search_records():

    result = asyncio.run(
        run_tool("search_records", {"keyword": "employee"})
    )

    assert not result.isError
    assert "Employee onboarding document" in result.content[0].text

def test_calculate_total():

    result = asyncio.run(
        run_tool(
            "calculate_total",
            {"amount": 250, "quantity": 4}
        )
    )

    assert not result.isError
    assert "1000.0" in result.content[0].text
