
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langgraph.graph import StateGraph, START, END
from graphs.state import ResearchState
from graphs.agent import search_agent, summary_agent, reviewer_agent
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver
import psycopg
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

builder = StateGraph(ResearchState)

builder.add_node("search_agent", search_agent)
builder.add_node("summary_agent", summary_agent)
builder.add_node("reviewer_agent", reviewer_agent)

builder.add_edge(START, "search_agent")
builder.add_edge("search_agent", "summary_agent")
builder.add_edge("summary_agent", "reviewer_agent")
builder.add_edge("reviewer_agent", END)

_conn = psycopg.connect(DATABASE_URL, autocommit=True)
checkpointer = PostgresSaver(_conn)
checkpointer.setup()

research_graph = builder.compile(checkpointer=checkpointer)
