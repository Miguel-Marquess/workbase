from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from workbase.repositories.database import get_session
from workbase.schemas.users import UserPublic, UserCreate
from workbase.models.users import UserModel
from workbase.core.security import get_password_hash

router = APIRouter(prefix='/users', tags=['users'])

@router.get('/')
async def get_user():
    pass

@router.post('/', response_model=UserPublic, status_code=201)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_session)):
    user_db = UserModel(
        **user.model_dump(exclude={'password'}), 
        password=get_password_hash(user.password)
    )

    session.add(user_db)

    await session.commit()
    await session.refresh(user_db)

    return user_db