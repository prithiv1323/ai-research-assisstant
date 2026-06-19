from tools import search_web

def search_node(state):

    topic = state["topic"]
    plan = state["plan"]

    search_results = []

    sections = plan.split("\n")

    for section in sections:

        section = section.strip()

        if not section:
            continue

        query = f"{topic} {section}"

        print(f"Searching: {query}")

        result = search_web(query)

        search_results.append(
            {
                "section": section,
                "result": result
            }
        )

    return {
        "search_results": search_results
    }