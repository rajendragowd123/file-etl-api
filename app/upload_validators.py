from pathlib import Path

from werkzeug.utils import secure_filename


def validate_upload(file, allowed_extensions):
    if file is None or not file.filename:
        return ["file is required (form field named 'file')"]

    errors = []
    clean_name = secure_filename(file.filename)
    extension = Path(file.filename).suffix.lower()

    if not clean_name:
        errors.append("file name is not valid")
    elif len(clean_name) > 255:
        errors.append("file name must be 255 characters or less")

    if extension not in allowed_extensions:
        allowed = ", ".join(sorted(allowed_extensions))
        errors.append(f"file type must be one of: {allowed}")

    return errors