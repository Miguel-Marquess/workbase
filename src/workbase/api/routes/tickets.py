from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from workbase.repositories.database import get_session

router = APIRouter(prefix='tasks/')

@router.get('/')
async def create_ticket(
    session: AsyncSession = Depends(get_session)
):
    pass