from flask import current_app

_listeners = {}


def subscribe(event_name, handler):
    handlers = _listeners.setdefault(event_name, [])
    if handler not in handlers:
        handlers.append(handler)


def publish(event_name, **data):
    for handler in _listeners.get(event_name, []):
        try:
            handler(**data)
        except Exception:
            current_app.logger.exception("Listener failed for %s", event_name)