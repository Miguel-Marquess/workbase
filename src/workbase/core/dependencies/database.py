from typing import Annotated

from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from workbase.repositories.database import get_session

T_Session = Annotated[AsyncSession, Depends(get_session)]
