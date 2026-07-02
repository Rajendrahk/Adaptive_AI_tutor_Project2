from langgraph.graph import StateGraph
from langgraph.graph import END

from graph.state import TutorState

from agents.router import router_agent
from agents.tutor import tutor_agent
from agents.quiz import quiz_agent
from agents.planner import planner_agent
from agents.evaluator import evaluator_agent
from agents.memory import memory_agent

from graph.checkpoint import checkpointer


builder = StateGraph(TutorState)

builder.add_node("router", router_agent)
builder.add_node("tutor", tutor_agent)
builder.add_node("quiz", quiz_agent)
builder.add_node("planner", planner_agent)
builder.add_node("evaluator", evaluator_agent)
builder.add_node("memory", memory_agent)


builder.set_entry_point("router")


def router_condition(state):
    return state["next_node"]


builder.add_conditional_edges(
    "router",
    router_condition,
    {
        "tutor": "tutor",
        "quiz": "quiz",
        "planner": "planner",
        "evaluator": "evaluator"
    }
)


builder.add_edge("tutor", "memory")
builder.add_edge("quiz", "memory")
builder.add_edge("planner", "memory")
builder.add_edge("evaluator", "memory")

builder.add_edge("memory", END)


graph = builder.compile()


def build_graph():
    return graph