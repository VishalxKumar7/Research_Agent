from pydantic import BaseModel
import uuid

class ReportRequest(BaseModel):
    topic: str


class ReportResponse(BaseModel):
    session_id: str
    topic: str
    key_points: list
    final_report: str
    sources: list