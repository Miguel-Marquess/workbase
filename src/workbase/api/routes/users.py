from fastapi import APIRouter

from workbase.core.dependencies.auth import CurrentUser
from workbase.core.dependencies.database import T_Session
from workbase.core.security import get_password_hash
from workbase.models.db_models import UserModel
from workbase.schemas.users import UserCreate, UserPublic, UserUpdate

router = APIRouter(prefix='/api/v1/users', tags=['users'])


@router.get('/')
async def get_user():
    pass


@router.post('/', response_model=UserPublic, status_code=201)
async def create_user(user: UserCreate, session: T_Session):
    user_db = UserModel(
        **user.model_dump(exclude={'password'}),
        password=get_password_hash(user.password),
    )

    # user already exist
    session.add(user_db)

    await session.commit()
    await session.refresh(user_db)
    await session.refresh(user_db, attribute_names=['tickets'])

    return user_db


@router.get('/')
async def me(session: T_Session):
    pass


@router.patch('/', response_model=UserPublic, status_code=200)
async def update_user(current_user: CurrentUser, user: UserUpdate, session: T_Session):
    pass
