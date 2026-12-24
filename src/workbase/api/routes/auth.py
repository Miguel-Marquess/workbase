from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select

from workbase.core.dependencies.database import T_Session
from workbase.core.exceptions.auth import DataIncorrect
from workbase.core.security import create_access_token, verify_password
from workbase.models.db_models import UserModel
from workbase.schemas.auth import Token

router = APIRouter(prefix='/api/v1/auth', tags=['login'])


@router.post('/login', response_model=Token)
async def login(
    session: T_Session, form: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> dict[str, str]:
    user = await session.scalar(
        select(UserModel).where(UserModel.email == form.username)
    )

    if not user or not verify_password(form.password, user.password):
        raise DataIncorrect()

    token = create_access_token({'sub': form.username})

    return {'access_token': token, 'token_type': 'Bearer'}
