# create a @tool function search_menu_catalog that uses the retriever to search the menu catalog
from langchain.tools import tool
from snackstack.data.menu import menu_items
from snackstack.tools.rag import retriever

@tool
def search_menu_catalog(query: str) -> str:
    return retriever.get_relevant_documents(query)