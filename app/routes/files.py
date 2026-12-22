from flask import Blueprint, request

from app import store
from app.errors import NotFoundError, ValidationError
from app.validators import validate_file_payload

files_bp = Blueprint("files", __name__)


@files_bp.get("/files")
def list_files():
    text = request.args.get("name")
    if text:
        files = store.search_files(text)
    else:
        files = store.list_files()
    return {"files": files}, 200


@files_bp.get("/files/count")
def count_files():
    total = store.count_files()
    return {"count": total}, 200


@files_bp.get("/files/<int:file_id>")
def get_file(file_id):
    item = store.get_file(file_id)
    if item is None:
        raise NotFoundError("File not found")
    return item, 200


@files_bp.post("/files")
def create_file():
    data = request.get_json(silent=True)
    errors = validate_file_payload(data)
    if errors:
        raise ValidationError(details=errors)

    item = store.add_file(data["name"].strip())
    return item, 201


@files_bp.delete("/files/<int:file_id>")
def remove_file(file_id):
    if not store.delete_file(file_id):
        raise NotFoundError("File not found")
    return "", 204