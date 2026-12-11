from flask import Flask

from .error_handlers import register_error_handlers
from .routes import register_routes


def create_app():
    app = Flask(__name__)
    register_routes(app)
    register_error_handlers(app)
    return app