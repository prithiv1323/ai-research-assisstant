from langgraph.graph import StateGraph, END

from state import ResearchState
from planner import planner_node
from agents.search_agent import search_node
from agents.analysis_agent import analysis_node
from agents.report_agent import report_node

builder = StateGraph(ResearchState)

builder.add_node("planner", planner_node)
builder.add_node("search", search_node)
builder.add_node("analysis", analysis_node)
builder.add_node("report", report_node)

builder.set_entry_point("planner")

builder.add_edge("planner", "search")
builder.add_edge("search", "analysis")
builder.add_edge("analysis", "report")
builder.add_edge("report", END)

graph = builder.compile()


