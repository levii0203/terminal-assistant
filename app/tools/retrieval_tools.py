import os
from uuid import uuid4
from langchain_core.tools import tool
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from vectordb.pc import Vector_store 

@tool
def retrieve_code_from_file(filepath: str, query: str) -> str:
    """
    Retrieve relevant code snippets from a file based on a query.

    Args:
        filepath (str): The path of a file.
        query (str): The search query.

    Returns:
        str: Matching code snippets or an error message.
    """
    ###############################################################
    try:
        #check file
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        # Read file
        with open(filepath, "r", encoding="utf-8") as file:
            file_content = file.read()

        # Create Document
        doc_id = str(uuid4())
        document = Document(page_content=file_content, metadata={"id": doc_id})

        # Split text into chunks
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=0)
        docs = text_splitter.split_documents([document])

        # Add to vector store
        Vector_store.add_documents(docs)

        # Search in vector store
        results = Vector_store.similarity_search(query, k=5)

        # Clean up (delete newly added doc entries)
        Vector_store.delete(ids=[doc.metadata["id"] for doc in docs])

        # Return results
        if results:
            return "\n\n".join([res.page_content for res in results])
        else:
            return "No relevant code found for the query."
    except TypeError as e:
        return f"Error: Invalid input type for filepath or code: {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"
    
Retrieval_tools = [retrieve_code_from_file]