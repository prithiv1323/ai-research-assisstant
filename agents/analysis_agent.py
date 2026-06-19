from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def analysis_node(state):

    search_results = state["search_results"]

    prompt = f"""
    You are a senior research analyst.

    Analyze the following research findings.

    Research Data:
    {search_results}

    Your tasks:

    1. Remove duplicate information
    2. Extract key insights
    3. Identify trends
    4. Identify risks
    5. Identify opportunities

    Return a structured analysis.
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }