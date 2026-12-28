from pathlib import Path

from flask import Blueprint, current_app, request
from werkzeug.utils import secure_filename

from app import events, storage, store
from app.errors import ValidationError
from app.upload_validators import validate_upload

uploads_bp = Blueprint("uploads", __name__)


@uploads_bp.post("/uploads")
def create_upload():
    file = request.files.get("file")
    allowed = current_app.config["ALLOWED_EXTENSIONS"]
    errors = validate_upload(file, allowed)
    if errors:
        raise ValidationError(details=errors)

    original_name = secure_filename(file.filename)
    extension = Path(file.filename).suffix.lower()
    stored_name, size = storage.save_upload(file, extension)

    try:
        item = store.add_file(original_name, stored_name, size)
    except Exception:
        storage.delete_saved_file(stored_name)
        raise

    events.publish("file_uploaded", file=item)
    return store.get_file(item["id"]), 201