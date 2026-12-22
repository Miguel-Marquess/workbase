from workbase.models.db_models import UserModel
from fastapi import Depends
from typing import Annotated
from workbase.core.security import get_current_user

CurrentUser = Annotated[UserModel, Depends(get_current_user)]