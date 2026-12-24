from sqlmodel import SQLModel
from workbase.core.base_models.models import Comments
from workbase.core.base_models.mixins import TimeStampModel, ID

class CommentsSchema(Comments):
    ...

class CommentsCreate(CommentsSchema):
    ...

class CommentsPublic(CommentsSchema, TimeStampModel, ID):
    ...

class CommentsUpdate:
    content: str | None = None