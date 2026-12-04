from flask import request

from . import store

def register_routes(app):
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    @app.get("/files")
    def list_files():
        return {"files": store.list_files()}, 200

    @app.get("/files/<int:file_id>")
    def get_file(file_id):
        item = store.get_file(file_id)
        if item is None:
            return {"error": "File not found"}, 404
        return item, 200

    @app.post("/files")
    def create_file():
        data = request.get_json()
        item = store.add_file(data["name"])
        return item, 201

    @app.delete("/files/<int:file_id>")
    def remove_file(file_id):
        if not store.delete_file(file_id):
            return {"error": "File not found"}, 404
        return "", 204

