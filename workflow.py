
from typing import TypedDict

from langgraph.graph import StateGraph, END


class AgentState(TypedDict):
    message: str
    category: str
    result: str


def classify_request(state: AgentState) -> AgentState:
    message = state["message"].lower()

    if "data" in message or "report" in message:
        category = "data"
    elif "document" in message or "file" in message:
        category = "document"
    else:
        category = "general"

    return {
        **state,
        "category": category
    }


def data_workflow(state: AgentState) -> AgentState:
    return {
        **state,
        "result": "Data workflow selected"
    }


def document_workflow(state: AgentState) -> AgentState:
    return {
        **state,
        "result": "Document workflow selected"
    }


def general_workflow(state: AgentState) -> AgentState:
    return {
        **state,
        "result": "General workflow selected"
    }


def route_request(state: AgentState) -> str:
    return state["category"]


graph_builder = StateGraph(AgentState)

graph_builder.add_node("classify", classify_request)
graph_builder.add_node("data", data_workflow)
graph_builder.add_node("document", document_workflow)
graph_builder.add_node("general", general_workflow)

graph_builder.set_entry_point("classify")

graph_builder.add_conditional_edges(
    "classify",
    route_request,
    {
        "data": "data",
        "document": "document",
        "general": "general"
    }
)

graph_builder.add_edge("data", END)
graph_builder.add_edge("document", END)
graph_builder.add_edge("general", END)

workflow = graph_builder.compile()


if __name__ == "__main__":
    result = workflow.invoke({
        "message": "Generate a data report",
        "category": "",
        "result": ""
    })

    print("Category:", result["category"])
    print("Result:", result["result"])
  
