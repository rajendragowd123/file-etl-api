from pathlib import Path

from flask import current_app

from . import store
from .adapters import dataframe_to_records
from .decorators import timed
from .parsers import get_parser
from .transform import EtlError, clean_dataframe


def _fail(file_id, reason):
    store.add_log(file_id, "failed", f"ETL failed: {reason}")
    store.set_status(file_id, "failed")


def _summary_text(summary):
    return (
        f"{summary['rows_read']} rows read, "
        f"{summary['empty_rows_removed']} empty removed, "
        f"{summary['duplicates_removed']} duplicates removed, "
        f"{summary['rows_kept']} rows kept"
    )


@timed
def run_etl(file_id):
    stored_name = store.get_stored_name(file_id)
    if stored_name is None:
        return None

    path = Path(current_app.config["UPLOAD_FOLDER"]) / stored_name
    try:
        raw = get_parser(path.suffix).parse(path)
        clean, summary = clean_dataframe(raw)
        records = dataframe_to_records(clean)
    except EtlError as error:
        _fail(file_id, str(error))
        return None
    except Exception as error:
        current_app.logger.exception("ETL failed for file %s", file_id)
        _fail(file_id, f"file could not be read ({type(error).__name__})")
        return None

    try:
        saved = store.load_rows(file_id, records)
    except Exception:
        current_app.logger.exception("Load failed for file %s", file_id)
        _fail(file_id, "data could not be saved")
        return None

    columns = len(summary["columns"])
    store.add_log(file_id, "extract", f"{summary['rows_read']} rows, {columns} columns read")
    store.add_log(file_id, "transform", _summary_text(summary))
    store.add_log(file_id, "load", f"{saved} rows saved to database")
    store.set_status(file_id, "processed")
    return saved