from fastapi.exceptions import RequestValidationError
from fastapi import Request, HTTPException, status
from services import create_response

def exception(app):
    @app.exception_handler(HTTPException)
    def http_exception_handler(request: Request, exc: HTTPException):
        error_phrase = "Not Found" if exc.status_code == 404 else "Bad Request"
        return create_response(
            statusCode=exc.status_code,
            message=exc.detail,
            error=error_phrase,
            data=None,
            path=request.url.path
        )

    @app.exception_handler(RequestValidationError)
    def validation_exception_handle(request: Request, exc: RequestValidationError):
        return create_response(
            statusCode=status.HTTP_422_UNPROCESSABLE_CONTENT,
            message="Dữ liệu không hợp lệ",
            error="Unprocessable Entity",
            data=None,
            path=request.url.path
        )

    @app.exception_handler(Exception)
    def exception_handle(request: Request, exc: Exception):
        return create_response(
            statusCode=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Lỗi hệ thống nội bộ",
            error="Internal Server Error",
            data=None,
            path=request.url.path
        )