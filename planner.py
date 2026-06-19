from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def planner_node(state):

    topic = state["topic"]

    prompt = f"""
    You are a research planning expert.

    Create a research plan for:

    {topic}

    Return only 5 major research sections.

    Example:

    1. Market Overview
    2. Applications
    3. Benefits
    4. Challenges
    5. Future Trends
    """

    response = llm.invoke(prompt)

    return {
        "plan": response.content
    }