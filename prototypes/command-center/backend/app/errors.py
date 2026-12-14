"""Stable, non-sensitive error codes (design section 3)."""


class ApiError(Exception):
    def __init__(self, status: int, code: str, retry_after: int | None = None):
        super().__init__(code)
        self.status = status
        self.code = code
        self.retry_after = retry_after


AUTH_REQUIRED = (401, "AUTH_REQUIRED")
PERMISSION_DENIED = (403, "PERMISSION_DENIED")
BUSINESS_NOT_FOUND = (404, "BUSINESS_NOT_FOUND")
INVALID_PARAMETER = (422, "INVALID_PARAMETER")
SERVICE_UNAVAILABLE = (503, "SERVICE_UNAVAILABLE")
INTERNAL_ERROR = (500, "INTERNAL_ERROR")


def raise_(err: tuple[int, str], retry_after: int | None = None):
    raise ApiError(err[0], err[1], retry_after)
