import math

from . import store
from .errors import ValidationError

STATUSES = ("uploaded", "processed", "failed")
MAX_PER_PAGE = 100


def _whole_number(args, key, default, errors, maximum=None):
    raw = args.get(key)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError:
        errors.append(f"{key} must be a whole number")
        return default
    if value < 1:
        errors.append(f"{key} must be 1 or more")
        return default
    if maximum is not None and value > maximum:
        errors.append(f"{key} must be {maximum} or less")
        return default
    return value

def parse_list_params(args):
    errors = []
    page = _whole_number(args, "page", 1, errors)
    per_page = _whole_number(args, "per_page", 10, errors, MAX_PER_PAGE)

    sort = args.get("sort", "id")
    if sort not in store.SORT_COLUMNS:
        allowed = ", ".join(store.SORT_COLUMNS)
        errors.append(f"sort must be one of: {allowed}")

    order = args.get("order", "asc").lower()
    if order not in ("asc", "desc"):
        errors.append("order must be asc or desc")

    status = args.get("status")
    if status is not None and status not in STATUSES:
        errors.append(f"status must be one of: {', '.join(STATUSES)}")

    if errors:
        raise ValidationError(details=errors)

    name = (args.get("name") or "").strip() or None
    return {
        "name": name,
        "status": status,
        "sort": sort,
        "order": order,
        "page": page,
        "per_page": per_page,
    }


def list_files(args):
    params = parse_list_params(args)
    files, total = store.find_files(**params)
    return {
        "files": files,
        "page": params["page"],
        "per_page": params["per_page"],
        "total": total,
        "pages": math.ceil(total / params["per_page"]),
    }