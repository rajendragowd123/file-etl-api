import uuid
from pathlib import Path

from flask import current_app


def save_upload(file, extension):
    folder = Path(current_app.config["UPLOAD_FOLDER"])
    folder.mkdir(parents=True, exist_ok=True)

    stored_name = f"{uuid.uuid4().hex}{extension}"
    path = folder / stored_name
    file.save(str(path))
    return stored_name, path.stat().st_size


def delete_saved_file(stored_name):
    path = Path(current_app.config["UPLOAD_FOLDER"]) / stored_name
    path.unlink(missing_ok=True)