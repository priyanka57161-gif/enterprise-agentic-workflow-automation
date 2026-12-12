import asyncio
from typing import TypedDict

from langgraph.graph import StateGraph, END
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


MCP_SERVER_URL = "http://127.0.0.1:8000/mcp"


class AgentState(TypedDict):
    message: str
    category: str
    result: str


async def call_mcp_tool(
    tool_name: str,
    arguments: dict,
    retries: int = 3
):
    for attempt in range(1, retries + 1):
        try:
            async with streamablehttp_client(
                MCP_SERVER_URL
            ) as (read_stream, write_stream, _):

                async with ClientSession(
                    read_stream, write_stream
                ) as session:

                    await session.initialize()

                    response = await session.call_tool(
                        tool_name, arguments
                    )

                    if response.isError:
                        raise RuntimeError(
                            response.content[0].text
                        )

                    return response.content[0].text

        except Exception as error:
            if attempt == retries:
                return f"Tool execution failed: {error}"

            await asyncio.sleep(1)


def classify_request(state: AgentState) -> AgentState:
    message = state["message"].lower()

    # Check specific requests before general keywords
    if "calculate" in message or "total" in message:
        category = "calculation"

    elif "document" in message or "file" in message:
        category = "document"

    elif "search" in message or "employee" in message:
        category = "search"

    elif "data" in message or "report" in message:
        category = "data"

    else:
        category = "general"

    return {**state, "category": category}


async def execute_mcp_tool(state: AgentState) -> AgentState:
    message = state["message"].lower()

    if state["category"] == "calculation":
        result = await call_mcp_tool(
            "calculate_total",
            {"amount": 250, "quantity": 4}
        )

    elif state["category"] == "search":
        keyword = (
            "employee"
            if "employee" in message
            else "onboarding"
        )

        result = await call_mcp_tool(
            "search_records",
            {"keyword": keyword}
        )

    else:
        result = "No MCP tool selected for this request."

    return {**state, "result": result}


def process_other_request(state: AgentState) -> AgentState:
    return {
        **state,
        "result": (
            f"{state['category'].capitalize()} workflow selected"
        )
    }


def route_request(state: AgentState) -> str:
    return state["category"]


graph_builder = StateGraph(AgentState)

graph_builder.add_node("classify", classify_request)
graph_builder.add_node("execute_tool", execute_mcp_tool)
graph_builder.add_node("process_other", process_other_request)

graph_builder.set_entry_point("classify")

graph_builder.add_conditional_edges(
    "classify",
    route_request,
    {
        "calculation": "execute_tool",
        "search": "execute_tool",
        "data": "process_other",
        "document": "process_other",
        "general": "process_other"
    }
)

graph_builder.add_edge("execute_tool", END)
graph_builder.add_edge("process_other", END)

workflow = graph_builder.compile()


if __name__ == "__main__":
    async def main():
        result = await workflow.ainvoke({
            "message": "Calculate total amount",
            "category": "",
            "result": ""
        })

        print("Category:", result["category"])
        print("Result:", result["result"])

    asyncio.run(main())
    
