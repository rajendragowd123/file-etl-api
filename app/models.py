from datetime import datetime, timezone

from .extensions import db


def utc_now():
    return datetime.now(timezone.utc)


def as_utc(value):
    return value.replace(tzinfo=timezone.utc)


class UploadedFile(db.Model):
    __tablename__ = "uploaded_files"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    status = db.Column(
        db.String(20),
        nullable=False,
        default="uploaded",
        server_default="uploaded",
    )
    stored_name = db.Column(db.String(100), nullable=True)
    size_bytes = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)

    logs = db.relationship(
        "ProcessingLog",
        back_populates="file",
        cascade="all, delete-orphan",
        order_by="ProcessingLog.id",
    )
    rows = db.relationship(
        "FileRow",
        back_populates="file",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status,
            "size_bytes": self.size_bytes,
            "created_at": as_utc(self.created_at),
        }


class ProcessingLog(db.Model):
    __tablename__ = "processing_logs"

    id = db.Column(db.Integer, primary_key=True)
    file_id = db.Column(
        db.Integer,
        db.ForeignKey("uploaded_files.id"),
        nullable=False,
    )
    step = db.Column(db.String(50), nullable=False)
    message = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)

    file = db.relationship("UploadedFile", back_populates="logs")

    def to_dict(self):
        return {
            "id": self.id,
            "file_id": self.file_id,
            "step": self.step,
            "message": self.message,
            "created_at": as_utc(self.created_at),
        }


class FileRow(db.Model):
    __tablename__ = "file_rows"

    id = db.Column(db.Integer, primary_key=True)
    file_id = db.Column(
        db.Integer,
        db.ForeignKey("uploaded_files.id", ondelete="CASCADE"),
        nullable=False,
    )
    row_number = db.Column(db.Integer, nullable=False)
    data = db.Column(db.JSON, nullable=False)

    file = db.relationship("UploadedFile", back_populates="rows")