from flask import request

from . import store
from .errors import NotFoundError, ValidationError
from .validators import validate_file_payload

def register_routes(app):
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    @app.get("/files")
    def list_files():
        text = request.args.get("name")
        if text:
            files = store.search_files(text)
        else:
            files = store.list_files()
        return {"files": files}, 200

    @app.get("/files/<int:file_id>")
    def get_file(file_id):
        item = store.get_file(file_id)
        if item is None:
            raise NotFoundError("File not found")
        return item, 200

    @app.post("/files")
    def create_file():
        data = request.get_json(silent=True)
        errors = validate_file_payload(data)
        if errors:
            raise ValidationError(details=errors)

        item = store.add_file(data["name"].strip())
        return item, 201

    @app.delete("/files/<int:file_id>")
    def remove_file(file_id):
        if not store.delete_file(file_id):
            raise NotFoundError("File not found")
        return "", 204



