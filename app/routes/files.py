from flask import Blueprint, request

from app import file_service, store, upload_service
from app.errors import NotFoundError
from app.schemas import (
    file_create_schema,
    file_schema,
    files_schema,
    load_or_raise,
    log_create_schema,
    log_schema,
    logs_schema,
)

files_bp = Blueprint("files", __name__)


@files_bp.get("/files")
def list_files():
    result = file_service.list_files(request.args)
    return {**result, "files": files_schema.dump(result["files"])}, 200


@files_bp.get("/files/count")
def count_files():
    total = store.count_files()
    return {"count": total}, 200


@files_bp.get("/files/<int:file_id>")
def get_file(file_id):
    item = store.get_file(file_id)
    if item is None:
        raise NotFoundError("File not found")
    return file_schema.dump(item), 200


@files_bp.get("/files/<int:file_id>/summary")
def get_summary(file_id):
    summary = store.get_summary(file_id)
    if summary is None:
        raise NotFoundError("File not found")
    return summary, 200


@files_bp.post("/files")
def create_file():
    payload = request.get_json(silent=True)
    data = load_or_raise(file_create_schema, payload)

    item = store.add_file(data["name"].strip())
    return file_schema.dump(item), 201


@files_bp.delete("/files/<int:file_id>")
def remove_file(file_id):
    if not upload_service.delete_upload(file_id):
        raise NotFoundError("File not found")
    return "", 204


@files_bp.get("/files/<int:file_id>/logs")
def list_logs(file_id):
    logs = store.list_logs(file_id)
    if logs is None:
        raise NotFoundError("File not found")
    return {"logs": logs_schema.dump(logs)}, 200


@files_bp.post("/files/<int:file_id>/logs")
def create_log(file_id):
    payload = request.get_json(silent=True)
    data = load_or_raise(log_create_schema, payload)

    log = store.add_log(file_id, data["step"].strip(), data["message"].strip())
    if log is None:
        raise NotFoundError("File not found")
    return log_schema.dump(log), 201