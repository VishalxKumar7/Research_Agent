from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import uuid
from dotenv import load_dotenv

from workflow.workflow import research_graph
from database.connection import get_db, create_tables
from database.crud import save_report, get_all_reports
from schema.model import ReportRequest, ReportResponse

from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
create_tables()

@app.get("/")
async def health_check():
    return {"status": "running", "message": "AI Research Agent is ready"}


@app.post("/research", response_model=ReportResponse)
async def create_research_report(request: ReportRequest, db: Session = Depends(get_db)):
    session_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": session_id}}

    try:
        result = research_graph.invoke({
        "topic": request.topic,
        "raw_results": [],
        "sources": [],
        "key_points": [],
        "summary": "",
        "final_report": ""
        }, config)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    save_report(
        db=db,
        session_id=session_id,
        topic=request.topic,
        key_points=result["key_points"],
        final_report=result["final_report"],
        sources=result["sources"]
    )

    return ReportResponse(
        session_id=session_id,
        topic=request.topic,
        key_points=result["key_points"],
        final_report=result["final_report"],
        sources=result["sources"]
    )



@app.get("/reports", response_model=list[ReportResponse])
async def reports(db: Session = Depends(get_db)):
    report  = get_all_reports(db)
    return report