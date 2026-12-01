# Build a retrieval-augmented generation (RAG) pipeline
# Convert menu items to LangChain Documents, create a ChromaDB vector store, expose a retrieval interface for querying menu items
import os
from langchain_chroma import Chroma
from snackstack.config import embeddings

from langchain_core.documents import Document
from snackstack.data.menu import menu

documents = [Document(page_content= ", ".join([item["item_name"], item["description"]]), 
                      metadata={"item_id": item["item_id"], "item_name": item["item_name"], "cuisine": item["cuisine"], "price": item["price"], "dietary_tags": ", ".join(item["dietary_tags"]), "rating": item["rating"], "availability": item["availability"]}) 
            for item in menu]

item_ids=[str(item["item_id"]) for item in menu]
vectorstore = Chroma.from_documents(documents, embeddings, collection_name="menu_items", persist_directory="./chroma_db", ids=item_ids)

def query_menu_items(query: str, top_k: int = 5) -> str:
    """
    Query the menu items using the provided query string and return the top_k results.
    
    Args:
        query (str): The query string to search for in the menu items.
        top_k (int): The number of top results to return. Default is 5.
        
    Returns:
        str: A formatted string containing the top_k menu items that match the query.
    """
    # Perform similarity search with relevance scores on the vector store
    results = vectorstore.similarity_search_with_relevance_scores(query, k=top_k)
    
    # Format the results into a readable string
    formatted_results = "\n".join([
        f"Item Name: {doc.metadata['item_name']}, Cuisine: {doc.metadata['cuisine']}, Price: {doc.metadata['price']}, Dietary Tags: {doc.metadata['dietary_tags']}, Rating: {doc.metadata['rating']}, Availability: {'Yes' if doc.metadata['availability'] else 'No'}, Similarity Score: {score:.4f}"
        for doc, score in results
    ])
    
    return formatted_results