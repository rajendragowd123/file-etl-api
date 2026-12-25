def name_required(data):
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return "name is required and must be text"


def name_length(data):
    name = data.get("name")
    if isinstance(name, str) and len(name) > 255:
        return "name must be 255 characters or less"


def name_extension(data):
    name = data.get("name")
    if isinstance(name, str) and name.strip():
        if not name.lower().endswith((".csv", ".xlsx")):
            return "name must end with .csv or .xlsx"


RULES = [name_required, name_length, name_extension]


def validate_file_payload(data):
    if not isinstance(data, dict):
        return ["Body must be a JSON object"]

    errors = []
    for rule in RULES:
        message = rule(data)
        if message:
            errors.append(message)
    return errors


LOG_FIELDS = {"step": 50, "message": 255}


def validate_log_payload(data):
    if not isinstance(data, dict):
        return ["Body must be a JSON object"]

    errors = []
    for field, limit in LOG_FIELDS.items():
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{field} is required and must be text")
        elif len(value.strip()) > limit:
            errors.append(f"{field} must be {limit} characters or less")
    return errors