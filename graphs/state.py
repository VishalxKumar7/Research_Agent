## Graph State

from typing import TypedDict, Annotated, List
from langchain_core.messages import AnyMessage
import operator

class ResearchState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]

    topic: str
    raw_results: List[str]
    sources: List[str]
    key_points: List[str]
    summary: str
    final_report: str
