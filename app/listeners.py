from . import store
from .events import subscribe


def log_upload(file):
    message = f"File received ({file['size_bytes']} bytes)"
    store.add_log(file["id"], "uploaded", message)


def register_listeners():
    subscribe("file_uploaded", log_upload)