from langgraph.graph import StateGraph, END

from app.graph.state import ScholarshipState

from app.agents.identity_agent import identity_agent
from app.agents.eligibility_agent import eligibility_agent
from app.agents.planner_agent import planner_agent


graph = StateGraph(ScholarshipState)

graph.add_node("identity", identity_agent)
graph.add_node("eligibility", eligibility_agent)
graph.add_node("planner", planner_agent)

graph.set_entry_point("identity")

graph.add_edge("identity", "eligibility")
graph.add_edge("eligibility", "planner")
graph.add_edge("planner", END)

workflow = graph.compile()