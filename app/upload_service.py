from pathlib import Path

from werkzeug.utils import secure_filename

from . import events, storage, store


def handle_upload(file):
    original_name = secure_filename(file.filename)
    extension = Path(file.filename).suffix.lower()
    stored_name, size = storage.save_upload(file, extension)

    try:
        item = store.add_file(original_name, stored_name, size)
    except Exception:
        storage.delete_saved_file(stored_name)
        raise

    events.publish("file_uploaded", file=item)
    return store.get_file(item["id"])


def delete_upload(file_id):
    stored_name = store.get_stored_name(file_id)
    if not store.delete_file(file_id):
        return False
    if stored_name:
        storage.delete_saved_file(stored_name)
    return True