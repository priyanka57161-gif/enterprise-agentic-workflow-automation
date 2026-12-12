# Enterprise Agentic Workflow Automation System

## Project Overview

An agentic workflow automation system built using Python, LangGraph, and Model Context Protocol (MCP). It demonstrates automated workflow routing, external tool integration, retry handling, and automated testing.

## Technologies Used

- Python
- LangGraph
- LangChain
- Model Context Protocol (MCP)
- Pytest
- GitHub Actions

## Key Features

- Graph-based workflow orchestration using LangGraph.
- Conditional routing based on workflow categories.
- MCP server exposing enterprise tools.
- Record search and calculation tools.
- Retry handling for tool execution failures.
- Automated tests using Pytest.
- Continuous Integration using GitHub Actions.

## Available MCP Tools

1. search_records

Searches enterprise records using a keyword.

2. calculate_total

Calculates the total amount using amount and quantity.

## Testing

Automated tests validate MCP tool execution and expected results.

GitHub Actions runs the tests automatically when code is pushed to the main branch.

## Project Structure

enterprise-agentic-workflow-automation/
│
├── mcp_server.py
├── test_agentic_workflow.py
├── requirements.txt
├── Enterprise_Agentic_Workflow_Automation.ipynb.txt
└── .github/
    └── workflows/
        └── python-tests.yml

## Execution

Install dependencies:

pip install -r requirements.txt

Start the MCP server:

python mcp_server.py

Run tests:

pytest -v

## Author

Priyanka Erla
