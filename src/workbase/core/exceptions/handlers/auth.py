
from fastapi.responses import JSONResponse
from fastapi import Request
from workbase.core.exceptions.auth import (
    DataIncorrect, InvalidCredentials, SignatureExpired)


async def data_incorrect(
    req: Request, exc: DataIncorrect
) -> JSONResponse:
    return JSONResponse(
        content={
            'detail': 'Email or Password incorrect.'
        },
        status_code=400
    )

async def invalid_credentials(
    req: Request, exc: InvalidCredentials
) -> JSONResponse:
    return JSONResponse(
        content={
            'detail': 'Invalid Credentials. Forbidden'
        },
        status_code=401
    )

async def expired_signature(req: Request, exc: SignatureExpired) -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content={'detail': 'Signature has expired.'},
    )


auth_exceptions_handlers = {
    DataIncorrect: data_incorrect,
    InvalidCredentials: invalid_credentials,
    SignatureExpired: expired_signature
}