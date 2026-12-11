class AppError(Exception):
    status_code = 500
    message = "something went wrong"

    def __init__ (self, message=None, details=None):
        if message:
            self.message = message
        self.details = details
        super().__init__(self.message)

    def to_dict(self):
        data = {"error": self.message}
        if self.details:
            data["details"] = self.details
        return data

class NotFoundError(AppError):
    status_code = 404
    message = "Resource not found"

class ValidationError(AppError):
    status_code = 400
    message = "Validation failed"
