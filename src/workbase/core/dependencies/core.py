from sqlmodel.ext.asyncio.session import AsyncSession
from workbase.repositories.database import get_session
from fastapi import Depends
from typing import Annotated

T_Session = Annotated[AsyncSession, Depends(get_session)]