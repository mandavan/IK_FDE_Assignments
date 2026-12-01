# create a @tool function search_menu_catalog that uses the retriever to search the menu catalog
from langchain.tools import tool
from snackstack.tools.rag import query_menu_items

@tool
def search_menu_catalog(query: str) -> str:
    return query_menu_items(query, 3)