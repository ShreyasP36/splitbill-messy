from functools import wraps

from fastapi import HTTPException


class InvalidRequestError(ValueError):
    pass


class NotFoundError(LookupError):
    pass


def map_api_errors(fn):
    @wraps(fn)
    def inner(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except NotFoundError as error:
            raise HTTPException(status_code=404, detail=str(error)) from error
        except InvalidRequestError as error:
            raise HTTPException(status_code=400, detail=str(error)) from error

    return inner
