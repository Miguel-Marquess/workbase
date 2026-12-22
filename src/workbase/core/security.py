from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jwt import decode, encode
from jwt.exceptions import DecodeError
from pwdlib import PasswordHash
from sqlmodel import select

from workbase.core.dependencies.database import T_Session
from workbase.core.exceptions.auth import InvalidCredentials
from workbase.core.settings import Settings
from workbase.models.db_models import UserModel

pwd_context = PasswordHash.recommended()
auth_scheme = OAuth2PasswordBearer(tokenUrl='api/v1/auth/login')
settings = Settings()


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password=password)


def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


def create_access_token(claims: dict) -> dict[str, str]:
    to_encode = claims.copy()

    expire_time = datetime.now(tz=ZoneInfo('UTC')) + timedelta(
        minutes=settings.TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({'exp': expire_time})

    encoded = encode(to_encode, settings.TOKEN_SECRET_KEY, settings.ALGORITHM)

    return encoded


async def get_current_user(
    session: T_Session, access_token: str = Depends(auth_scheme)
) -> UserModel:
    def decode_bearer_token(jwt: str):
        credentials = decode(
            access_token, settings.TOKEN_SECRET_KEY, settings.ALGORITHM
        )
        if not credentials.get('sub') or not credentials.get('exp'):
            raise InvalidCredentials
        return credentials

    try:
        payload_decoded = decode_bearer_token()
    except DecodeError:
        raise InvalidCredentials()
    user = await session.scalar(
        select(UserModel).where(UserModel.email == payload_decoded.get('sub'))
    )

    if not user:
        raise InvalidCredentials

    return user
