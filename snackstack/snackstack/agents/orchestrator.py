# Build the Orchestrator: use llm.with_structured_output() with a Pydantic model that returns a list of agent names + reasoning for the selection of each agent. The orchestrator will receive a user query and decide which agent(s) to use to answer the query. It will then return the selected agent(s) and the reasoning for their selection.
from typing import Literal

from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from snackstack.agents.prompts import orchestrator_prompt
from snackstack.config import llm
from snackstack.logger import setup_logger
from snackstack.state import StackState

logger = setup_logger("orchestrator")

AgentName = Literal["MenuAgent", "OrderAgent"]

class OrchestratorResult(BaseModel):
    agent: AgentName = Field(..., description="The name of the selected agent")
    reasoning: str = Field(..., description="The reasoning for selecting this agent")

class OrchestratorOutput(BaseModel):
    results: list[OrchestratorResult] = Field(..., description="A list of selected agents and their reasoning")

def orchestrator_node(state: StackState) -> dict[str, str]:
    """
    Orchestrator node that receives a user query and decides which agent(s) to use to answer the query.
    
    Args:
        state (StackState): The current state of the stack, containing the user query.
    """

    user_query = state.get("user_query")

    orchestrator = llm.with_structured_output(OrchestratorOutput)
    orchestrator_prompt_template = ChatPromptTemplate.from_template(orchestrator_prompt)
    prompt = orchestrator_prompt_template.format_prompt(user_query=user_query)
    result = orchestrator.invoke(prompt)

    selected_agents = [item.agent for item in result.results]
    for item in result.results:
        logger.info(f"Selected {item.agent}: {item.reasoning}")

    return {"route": ", ".join(selected_agents)}