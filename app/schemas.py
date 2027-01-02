from marshmallow import Schema, fields, validate
from marshmallow import ValidationError as SchemaError

from .errors import ValidationError


def _not_blank(value):
    if not value.strip():
        raise SchemaError("must not be blank")


def _allowed_extension(value):
    if not value.strip().lower().endswith((".csv", ".xlsx")):
        raise SchemaError("must end with .csv or .xlsx")


class FileCreateSchema(Schema):
    name = fields.String(
        required=True,
        validate=[_not_blank, validate.Length(max=255), _allowed_extension],
    )


class LogCreateSchema(Schema):
    step = fields.String(
        required=True,
        validate=[_not_blank, validate.Length(max=50)],
    )
    message = fields.String(
        required=True,
        validate=[_not_blank, validate.Length(max=255)],
    )


class FileSchema(Schema):
    id = fields.Integer()
    name = fields.String()
    status = fields.String()
    size_bytes = fields.Integer(allow_none=True)
    created_at = fields.DateTime()


class LogSchema(Schema):
    id = fields.Integer()
    file_id = fields.Integer()
    step = fields.String()
    message = fields.String()
    created_at = fields.DateTime()


file_create_schema = FileCreateSchema()
log_create_schema = LogCreateSchema()
file_schema = FileSchema()
files_schema = FileSchema(many=True)
log_schema = LogSchema()
logs_schema = LogSchema(many=True)


def load_or_raise(schema, data):
    try:
        return schema.load(data)
    except SchemaError as error:
        raise ValidationError(details=error.messages) from error