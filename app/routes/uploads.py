from flask import Blueprint, current_app, request

from app import upload_service
from app.errors import ValidationError
from app.schemas import file_schema
from app.upload_validators import validate_upload

uploads_bp = Blueprint("uploads", __name__)


@uploads_bp.post("/uploads")
def create_upload():
    file = request.files.get("file")
    allowed = current_app.config["ALLOWED_EXTENSIONS"]
    errors = validate_upload(file, allowed)
    if errors:
        raise ValidationError(details={"file": errors})

    item = upload_service.handle_upload(file)
    return file_schema.dump(item), 201