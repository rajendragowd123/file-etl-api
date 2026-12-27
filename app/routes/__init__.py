from .files import files_bp
from .health import health_bp
from .uploads import uploads_bp


def register_routes(app):
    app.register_blueprint(health_bp)
    app.register_blueprint(files_bp)
    app.register_blueprint(uploads_bp)