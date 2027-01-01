from .extensions import db
from .models import FileRow, ProcessingLog, UploadedFile

SORT_COLUMNS = {
    "id": UploadedFile.id,
    "name": UploadedFile.name,
    "status": UploadedFile.status,
    "size_bytes": UploadedFile.size_bytes,
    "created_at": UploadedFile.created_at,
}


def _commit():
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise


def find_files(
    name=None,
    status=None,
    sort="id",
    order="asc",
    page=1,
    per_page=10,
):
    query = db.select(UploadedFile)
    if name:
        query = query.where(UploadedFile.name.ilike(f"%{name}%"))
    if status:
        query = query.where(UploadedFile.status == status)

    count_query = db.select(db.func.count()).select_from(query.subquery())
    total = db.session.scalar(count_query)

    column = SORT_COLUMNS[sort]
    column = column.desc() if order == "desc" else column.asc()
    query = (
        query.order_by(column, UploadedFile.id)
        .limit(per_page)
        .offset((page - 1) * per_page)
    )
    files = db.session.scalars(query).all()
    return [f.to_dict() for f in files], total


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