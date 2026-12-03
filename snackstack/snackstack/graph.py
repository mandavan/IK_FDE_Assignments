from langgraph.graph import END, START, StateGraph
from snackstack.agents.orchestrator import orchestrator_node
from snackstack.agents.synthesizer import synthesizer_node
from snackstack.state import StackState
from snackstack.agents.menu_agent import menu_agent_node
from snackstack.agents.order_agent import order_agent_node
from langgraph.checkpoint.memory import MemorySaver

def route_agents(state: StackState) -> list[str]:
    route = state.get("route", "")
    targets = []
    if "MenuAgent" in route:
        targets.append("menu_agent_node")
    if "OrderAgent" in route:
        targets.append("order_agent_node")
    return targets

builder = StateGraph(StackState)
builder.add_node("orchestrator_node", orchestrator_node)
builder.add_node("synthesizer_node", synthesizer_node)
builder.add_node("menu_agent_node", menu_agent_node)
builder.add_node("order_agent_node", order_agent_node)
builder.add_edge(START, "orchestrator_node")
builder.add_conditional_edges("orchestrator_node", route_agents, ["menu_agent_node", "order_agent_node"])
builder.add_edge("synthesizer_node", END)

graph = builder.compile(checkpointer=MemorySaver())