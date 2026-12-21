from fastapi import APIRouter, Depends, HTTPException
from workbase.core.dependencies.core import T_Session
from workbase.schemas.auth import Token
from sqlmodel import select
from workbase.core.exceptions.auth import DataIncorrect
from workbase.models.users import UserModel
from typing import Annotated
from workbase.core.security import verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix='/api/v1/auth', tags=['login'])

@router.post('/login', response_model=Token)
async def login(session: T_Session, form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> dict[str, str]:
    user = await session.scalar(select(UserModel).where(UserModel.email == form.username))

    if not user or not verify_password(form.password, user.password):
        raise HTTPException(status_code=400, detail='Email or Password incorrect.')

    token = create_access_token({'sub': form.username})

    return {'access_token': token, 'token_type': 'Bearer'}