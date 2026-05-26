from langgraph.graph import StateGraph, END

from app.agents.orchestrator import orchestrator
from app.agents.coach_agent import coach_agent
from app.agents.nutrition_agent import nutrition_agent
from app.agents.recovery_agent import recovery_agent
from app.agents.research_agent import research_agent

from app.state.user_state import UserState

workflow = StateGraph(UserState)

workflow.add_node("orchestrator", orchestrator)
workflow.add_node("coach", coach_agent)
workflow.add_node("nutrition", nutrition_agent)
workflow.add_node("recovery", recovery_agent)
workflow.add_node("research", research_agent)

workflow.set_entry_point("orchestrator")

workflow.add_edge("orchestrator", "research")
workflow.add_edge("research", "coach")
workflow.add_edge("coach", "nutrition")
workflow.add_edge("nutrition", "recovery")
workflow.add_edge("recovery", END)

graph = workflow.compile()