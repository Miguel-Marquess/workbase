from typing import Annotated

from fastapi import Depends

from workbase.core.security import get_current_user
from workbase.models.db_models import UserModel

CurrentUser = Annotated[UserModel, Depends(get_current_user)]
