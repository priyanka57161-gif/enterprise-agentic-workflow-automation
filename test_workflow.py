import asyncio
import subprocess
import sys
import time

import pytest

from workflow import workflow


@pytest.fixture(scope="module")
def mcp_server():
    process = subprocess.Popen(
        [sys.executable, "mcp_server.py"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    time.sleep(5)

    if process.poll() is not None:
        raise RuntimeError("MCP server failed to start")

    yield

    process.terminate()
    process.wait(timeout=10)


def test_data_workflow():
    result = asyncio.run(workflow.ainvoke({
        "message": "Generate a data report",
        "category": "",
        "result": ""
    }))

    assert result["category"] == "data"
    assert result["result"] == "Data workflow selected"


def test_document_workflow():
    result = asyncio.run(workflow.ainvoke({
        "message": "Process employee document",
        "category": "",
        "result": ""
    }))

    assert result["category"] == "document"
    assert result["result"] == "Document workflow selected"


def test_general_workflow():
    result = asyncio.run(workflow.ainvoke({
        "message": "Hello assistant",
        "category": "",
        "result": ""
    }))

    assert result["category"] == "general"
    assert result["result"] == "General workflow selected"


def test_mcp_calculation(mcp_server):
    result = asyncio.run(workflow.ainvoke({
        "message": "Calculate total amount",
        "category": "",
        "result": ""
    }))

    assert result["category"] == "calculation"
    assert result["result"] == "1000.0"


def test_mcp_search(mcp_server):
    result = asyncio.run(workflow.ainvoke({
        "message": "Search employee records",
        "category": "",
        "result": ""
    }))

    assert result["category"] == "search"
    assert "Employee onboarding document" in result["result"]
    
