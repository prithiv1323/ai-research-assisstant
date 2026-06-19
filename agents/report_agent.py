from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def report_node(state):

    topic = state["topic"]
    analysis = state["analysis"]

    prompt = f"""
    Create a professional research report.

    Topic:
    {topic}

    Analysis:
    {analysis}

    Format:

    # Executive Summary

    # Key Findings

    # Industry Trends

    # Risks and Challenges

    # Opportunities

    # Conclusion

    Write in professional report style.
    """

    response = llm.invoke(prompt)

    return {
        "report": response.content
    }