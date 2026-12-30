from .extensions import db
from .models import FileRow, ProcessingLog, UploadedFile


def _commit():
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise


def list_files():
    query = db.select(UploadedFile).order_by(UploadedFile.id)
    files = db.session.scalars(query).all()
    return [f.to_dict() for f in files]


def get_file(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return None
    return row.to_dict()


def add_file(name, stored_name=None, size_bytes=None):
    row = UploadedFile(
        name=name,
        stored_name=stored_name,
        size_bytes=size_bytes,
    )
    db.session.add(row)
    _commit()
    return row.to_dict()


def delete_file(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return False
    db.session.delete(row)
    _commit()
    return True


def search_files(text):
    query = (
        db.select(UploadedFile)
        .where(UploadedFile.name.ilike(f"%{text}%"))
        .order_by(UploadedFile.id)
    )
    files = db.session.scalars(query).all()
    return [f.to_dict() for f in files]


def count_files():
    query = db.select(db.func.count()).select_from(UploadedFile)
    return db.session.scalar(query)


def get_stored_name(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return None
    return row.stored_name


def set_status(file_id, status):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return False
    row.status = status
    _commit()
    return True


def add_log(file_id, step, message):
    file_row = db.session.get(UploadedFile, file_id)
    if file_row is None:
        return None
    log = ProcessingLog(file=file_row, step=step, message=message)
    db.session.add(log)
    _commit()
    return log.to_dict()


def list_logs(file_id):
    file_row = db.session.get(UploadedFile, file_id)
    if file_row is None:
        return None
    return [log.to_dict() for log in file_row.logs]


def load_rows(file_id, records):
    rows = [
        FileRow(file_id=file_id, row_number=number, data=record)
        for number, record in enumerate(records, start=1)
    ]
    db.session.add_all(rows)
    _commit()
    return len(rows)


def _count_by_file(model, file_id):
    query = (
        db.select(db.func.count())
        .select_from(model)
        .where(model.file_id == file_id)
    )
    return db.session.scalar(query)


def get_summary(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return None
    return {
        "id": row.id,
        "name": row.name,
        "status": row.status,
        "size_bytes": row.size_bytes,
        "row_count": _count_by_file(FileRow, file_id),
        "log_count": _count_by_file(ProcessingLog, file_id),
    }