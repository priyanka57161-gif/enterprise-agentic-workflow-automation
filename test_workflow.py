from workflow import workflow


def test_data_workflow():
    result = workflow.invoke({
        "message": "Generate a data report",
        "category": "",
        "result": ""
    })

    assert result["category"] == "data"
    assert result["result"] == "Data workflow selected"


def test_document_workflow():
    result = workflow.invoke({
        "message": "Process employee document",
        "category": "",
        "result": ""
    })

    assert result["category"] == "document"
    assert result["result"] == "Document workflow selected"


def test_general_workflow():
    result = workflow.invoke({
        "message": "Hello assistant",
        "category": "",
        "result": ""
    })

    assert result["category"] == "general"
    assert result["result"] == "General workflow selected"
  
