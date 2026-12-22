from .extensions import db
from .models import UploadedFile

def list_files():
    query = db.select(UploadedFile).order_by(UploadedFile.id)
    files = db.session.scalars(query).all()
    return [f.to_dict() for f in files]


def get_file(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return None
    return row.to_dict()

def add_file(name):
    row = UploadedFile(name=name)
    db.session.add(row)
    db.session.commit()
    return row.to_dict()

def delete_file(file_id):
    row = db.session.get(UploadedFile, file_id)
    if row is None:
        return False
    db.session.delete(row)
    db.session.commit()
    return True

def search_files(text):
    query = (
        db.select(UploadedFile).where(UploadedFile.name.ilike(f"%{text}%"))
        .order_by(UploadedFile.id)
    )
    files = db.session.scalars(query).all()
    return [f.to_dict() for f in files]


def count_files():
    query = db.select(db.func.count()).select_from(UploadedFile)
    return db.session.scalar(query)

