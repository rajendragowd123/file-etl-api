from flask import Flask

from . import models
from .config import get_config
from .error_handlers import register_error_handlers
from .extensions import db
from .routes import register_routes


def create_app(config_class=None):
    app = Flask(__name__)
    app.config.from_object(config_class or get_config())

    db.init_app(app)
    with app.app_context():
        db.create_all()

    register_routes(app)
    register_error_handlers(app)
    return app