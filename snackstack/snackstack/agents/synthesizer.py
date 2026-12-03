from langchain_core.messages import HumanMessage, SystemMessage

from snackstack.agents.prompts import synthesizer_prompt
from snackstack.config import llm
from snackstack.logger import setup_logger
from snackstack.state import StackState

logger = setup_logger("synthesizer")


def synthesizer_node(state: StackState) -> dict:
    """Node to combine agent outputs, pass to LLM for final cleanup and return the synthesized response."""
    user_query = state.get("user_query", "")
    menu_response = state.get("menu_response")
    order_response = state.get("order_response")

    menu_text = getattr(menu_response, "content", menu_response) or "N/A"
    order_text = getattr(order_response, "content", order_response) or "N/A"

    messages = [
        SystemMessage(content=synthesizer_prompt),
        HumanMessage(
            content=(
                f"User Query: {user_query}\n\n"
                f"Menu Agent Response:\n{menu_text}\n\n"
                f"Order Agent Response:\n{order_text}"
            )
        ),
    ]

    response = llm.invoke(messages)
    logger.info("Synthesized final response.")

    return {"final_answer": response.content}