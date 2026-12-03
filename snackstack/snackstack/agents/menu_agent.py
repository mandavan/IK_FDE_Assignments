from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from snackstack.agents.prompts import menu_agent_prompt
from snackstack.config import llm
from snackstack.logger import setup_logger
from snackstack.state import StackState
from snackstack.tools.menu_tools import search_menu_catalog
from langgraph.types import Command
from typing import Literal

logger = setup_logger("menu_agent")

def menu_agent_node(state: StackState) -> Command[Literal["synthesizer_node"]]:
    """
    Menu Agent node that receives a user query and uses the search_menu_catalog tool to answer the query.

    Args:
        state (StackState): The current state of the stack, containing the user query.
    """
    user_query = state.get("user_query")
    menu_llm = llm.bind_tools([search_menu_catalog])

    messages = [
        SystemMessage(content=menu_agent_prompt),
        HumanMessage(content=user_query),
    ]

    max_iterations = 5
    response = None

    for i in range(max_iterations):
        response = menu_llm.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            logger.info(f"Final Answer (iteration {i + 1}): {response.content}")
            break

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_call_id = tool_call["id"]

            if tool_name == "search_menu_catalog":
                tool_output = search_menu_catalog.invoke(tool_args)
                messages.append(
                    ToolMessage(
                        content=str(tool_output),
                        tool_call_id=tool_call_id,
                        name=tool_name,
                    )
                )
            else:
                logger.warning(f"Unknown tool: {tool_name}")

    # Update state + explicitly route to synthesizer
    return Command(
        update={
            "menu_response": response,
        },
        goto="synthesizer_node",
    )
