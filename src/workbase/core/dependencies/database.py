from typing import Annotated
from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends
from workbase.repositories.database import get_session

T_Session = Annotated[AsyncSession, Depends(get_session)]