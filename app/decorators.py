import time
from functools import wraps

from flask import current_app


def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            seconds = time.perf_counter() - start
            current_app.logger.info(
                "%s took %.3f seconds", func.__name__, seconds
            )

    return wrapper