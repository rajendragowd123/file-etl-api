_files = []
_next_id = 1


def list_files():
    return _files


def get_file(file_id):
    for item in _files:
        if item["id"] == file_id:
            return item
    return None


def add_file(name):
    global _next_id
    item = {"id": _next_id, "name": name}
    _next_id += 1
    _files.append(item)
    return item


def delete_file(file_id):
    item = get_file(file_id)
    if item is None:
        return False
    _files.remove(item)
    return True


def search_files(text):
    text = text.lower()
    return [f for f in _files if text in f["name"].lower()]


def count_files():
    return len(_files)