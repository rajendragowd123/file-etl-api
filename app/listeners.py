from . import store
from .etl import run_etl
from .events import subscribe


def log_upload(file):
    message = f"File received ({file['size_bytes']} bytes)"
    store.add_log(file["id"], "uploaded", message)


def process_upload(file):
    run_etl(file["id"])


def register_listeners():
    subscribe("file_uploaded", log_upload)
    subscribe("file_uploaded", process_upload)