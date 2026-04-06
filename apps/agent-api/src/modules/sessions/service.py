from sqlmodel import Session as DBSession

from src.lib.db import engine
from src.models.session import Session


async def create_session():
    session = Session()
    with DBSession(engine) as db:
        db.add(session)
        db.commit()
        db.refresh(session)
        return {"id": session.id, "created_at": session.created_at.isoformat()}


async def delete_session(session_id: str):
    with DBSession(engine) as db:
        session = db.get(Session, session_id)
        if not session:
            return None
        db.delete(session)
        db.commit()
        return {"id": session_id, "deleted": True}
