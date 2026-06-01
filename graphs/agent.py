from langchain_openai import ChatOpenAI
from tavily import TavilyClient
from .state import ResearchState
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-5-nano")

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def tavily_tool(query: str) -> dict:

    response = client.search(
        query=query,
        max_results=5,
        search_depth="advanced",
        include_answer=True,
        topic="news"
    )

    raw_result = [r["content"] for r in response["results"]]
    source = [r["url"] for r in response["results"]] 

    return {"raw_results": raw_result, "sources": source}


def search_agent(state: ResearchState) -> dict:

    result = tavily_tool(f"{state['topic']} AI technology news 2026")

    return {"raw_results": result["raw_results"], "sources": result["sources"]}


def summary_agent(state: ResearchState) -> dict:
    research_text = "\n\n".join(state["raw_results"])

    Prompt = f"""You are an expert AI and Tech News Analyst
    
    Analyze the following search results about: {state["topic"]}

    Search Results: {research_text}

    Your task:
    1. Extract the top 5 most important key points as bullet pointers.
    2. Write a concise 2-3 paragraph summary of the findings

    Rules:
    - Focus only on AI & Tech related insights
    - Be factual, no opinions
    - Keep each key point under 20 words
    - Base everything strictly on the search results provided

    Format your response exactly like this:
    KEY POINTS:
    - point 1
    - point 2
    - point 3
    - point 4
    - point 5

    SUMMARY:
    Your summary paragraphs here
    """

    response = llm.invoke(Prompt)
    content = response.content

    result = content.split("SUMMARY:")

    key_points_section = result[0].replace("KEY POINTS:", "").strip()
    summary = result[1].strip()

    key_points = []
    for line in key_points_section.split('\n'):
        line = line.strip()
        if line.startswith("-"):
            line = line.lstrip("- ")
            key_points.append(line)

    return {"key_points": key_points, "summary": summary}



def reviewer_agent(state: ResearchState) -> dict:

    Prompt = f"""You are a Senior Tech Journalist.
    
    Write a professional research report on: {state["topic"]}

    Based on this summary:
    {state["summary"]}

    Key Points:
    {chr(10).join(f"- {point}" for point in state["key_points"])}

    Sources:
    {chr(10).join(state["sources"])}

    Write the report in this exact format:

    ## Executive Summary
    write 2-3 sentences overview here

    ## Key Developments
    list the key points here

    ## Impact & Implications
    write what this means for the AI and tech industry

    ## Sources 
    list the sources here

    Rules:
    - Be professional and factual
    - Do not add anything that is not in the summary
    - Keep it concise and easy to read
    """

    result = llm.invoke(Prompt)
    final_report = result.content

    return {"final_report": final_report}
