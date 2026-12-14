from flask import Blueprint
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health():
    return {"status": "ok"}, 200


@health_bp.get("/health/db")
def health_db():
    try:
        db.session.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return {"database": "unavailable"}, 503
    return {"database": "ok"}, 200