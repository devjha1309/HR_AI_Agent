@mcp.tool()
def search_hr_documents(question):
    """
    Search HR documents for relevant information based on the question.
    """
    # Use the RAG system to retrieve relevant documents
    results = rag_system.retrieve_documents(question)

    # Format the results for display
    formatted_results = [
        {
            "filename": result["filename"],
            "content": result["content"],
            "metadata": result.get("metadata", {}),
        }
        for result in results
    ]

    return formatted_results