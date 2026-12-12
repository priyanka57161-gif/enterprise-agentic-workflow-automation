
from mcp.server.fastmcp import FastMCP

mcp_server = FastMCP("Enterprise Workflow Tools")

@mcp_server.tool()
def search_records(keyword: str) -> str:
    """Search enterprise records using a keyword."""

    records = [
        "Employee onboarding document",
        "Customer payment record",
        "Enterprise data report"
    ]

    matches = [
        record for record in records
        if keyword.lower() in record.lower()
    ]

    if matches:
        return str(matches)

    return "No matching records found"


@mcp_server.tool()
def calculate_total(amount: float, quantity: int) -> float:
    """Calculate the total amount."""

    return amount * quantity


if __name__ == "__main__":
    mcp_server.run(transport="streamable-http")
