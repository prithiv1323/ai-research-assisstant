from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

topic = input("Enter research topic: ")

search_results = client.search(
    query=topic,
    max_results=5
)

prompt = f"""
You are a senior research analyst.

Topic:
{topic}

Research Data:
{search_results}

Generate a professional report with:

# Executive Summary

# Key Findings

# Industry Trends

# Challenges

# Future Opportunities

# Conclusion
"""

response = llm.invoke(prompt)

print("\n")
print(response.content)