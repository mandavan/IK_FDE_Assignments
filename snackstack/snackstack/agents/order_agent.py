import re

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from snackstack.agents.prompts import order_agent_prompt
from snackstack.config import llm
from snackstack.logger import setup_logger
from snackstack.state import StackState
from snackstack.tools.order_tools import get_order_status
from langgraph.types import Command, interrupt
from typing import Literal

ORDER_ID_PATTERN = r"\bORD-\d+\b"
logger = setup_logger("order_agent")

def order_agent_node(state: StackState) -> Command[Literal["synthesizer_node"]]:
    """Node for handling order-related queries."""
    user_query = state.get("user_query")
    menu_llm = llm.bind_tools([get_order_status])

    
    match = re.search(ORDER_ID_PATTERN, user_query, re.IGNORECASE)

    if match:
        order_id = match.group(0).upper()

    else:
        # 2. Identifier not found, pause graph
        order_id = interrupt(
            {
                "type": "missing_order_id",
                "message": "Please provide the order ID, for example ORD-123."
            }
        )

    messages = [
                SystemMessage(content=order_agent_prompt),
                HumanMessage(content=user_query + f". Order ID: {order_id}"),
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

            if tool_name == "get_order_status":
                tool_output = get_order_status.invoke(tool_args)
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
            "order_response": response,
        },
        goto="synthesizer_node",
    )