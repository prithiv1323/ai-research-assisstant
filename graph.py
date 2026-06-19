from planner import planner_node
from agents.search_agent import search_node
from agents.analysis_agent import analysis_node
from agents.report_agent import report_node

state = {
    "topic": "Agentic AI in Healthcare"
}

print("Running Planner Agent...")
state.update(planner_node(state))

print("Running Search Agent...")
state.update(search_node(state))

print("Running Analysis Agent...")
state.update(analysis_node(state))

print("Running Report Agent...")
state.update(report_node(state))

print(state["report"])








with open(
    "report.md",
    "w",
    encoding="utf-8"
) as f:
    f.write(state["report"])

print("\nReport saved to report.md")

result = graph.invoke(
    {
        "topic": "Agentic AI in Healthcare"
    }
)

print(result["report"])