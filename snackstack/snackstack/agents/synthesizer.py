from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from snackstack.agents.prompts import synthesizer_prompt
from snackstack.config import llm
from snackstack.logger import setup_logger
from snackstack.state import StackState
from langgraph.types import Command, interrupt

logger = setup_logger("synthesizer")

def synthesizer_node(state: StackState):
    """Node to combine agent outputs, pass to LLM for final cleanup and return the synthesized response."""
    user_query = state.get("user_query")
    menu_response = state.get("menu_response", {})
    order_response = state.get("order_response", {})

    messages = [
        SystemMessage(content=synthesizer_prompt),
        HumanMessage(content=user_query),
        ToolMessage(content=str(menu_response), tool_call_id="search_menu_catalog", name="search_menu_catalog"),
        ToolMessage(content=str(order_response), tool_call_id="get_order_status", name="get_order_status"),
    ]
    
    response = llm.invoke(messages)

    return {"synthesized_response": response}