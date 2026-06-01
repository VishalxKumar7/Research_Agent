from .model import ResearchReport

def save_report(db, session_id: str, topic: str, key_points: list, final_report: str, sources: list):
    report = ResearchReport(
        session_id = session_id,
        topic = topic,
        key_points = key_points,
        final_report = final_report,
        sources = sources
    )

    db.add(report)
    db.commit()
    db.refresh(report)

    return report


def get_report_by_session_id(db, session_id):
    report = db.query(ResearchReport).filter(ResearchReport.session_id == session_id)\
    .order_by(ResearchReport.created_at.desc()).all()

    return report


def get_all_reports(db):
    reports = db.query(ResearchReport).order_by(ResearchReport.created_at.desc()).all()
    return reports
