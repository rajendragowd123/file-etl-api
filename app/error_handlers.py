from werkzeug.exceptions import HTTPException

from .errors import AppError


def register_error_handlers(app):

    @app.errorhandler(AppError)
    def handle_app_error(error):
        return error.to_dict(), error.status_code

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        return {"error": error.description}, error.code

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        app.logger.exception("Unhandled error")
        return {"error": "Internal server error"}, 500