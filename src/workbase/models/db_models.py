from sqlmodel import Field, Relationship
from workbase.core.enums import Role
from workbase.core.base_models.models import (
    TimeStampModel, User, Categories, Comments, Tickets, Files, TicketsHistory)
import uuid

class UserModel(User, TimeStampModel, table=True):
    __tablename__ = 'users'

    role: Role = Field(
        max_length=20,
        nullable=False,
        default=Role.USER
    )
    password: str = Field(
        nullable=False,
        min_length=8
    )

    tickets: list['TicketsModel'] = Relationship(
        back_populates='user'
    )
    comments: list['Comments'] = Relationship(
        back_populates='user'
    )

    created_tickets: list["Tickets"] = Relationship(
        back_populates="creator",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.creator_id"
        }
    )

    assigned_tickets: list["Tickets"] = Relationship(
        back_populates="assigned_to",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.assigned_to_id"
        }
    )

    updated_tickets: list["Tickets"] = Relationship(
        back_populates="updated_by",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.updated_by"
        }
    )

    updated_comments: list["Comments"] = Relationship(
        back_populates="updated_by",
        sa_relationship_kwargs={
            "foreign_keys": "CommentsModel.updated_by"
        }
    )
    uploaded_files: list['FilesModel'] = Relationship(
        back_populates='uploaded_by',
        sa_relationship_kwargs={
            "foreign_keys": "FilesModel.uploaded_by_id"
        }
    )
    tickets_history: list['TicketsHistoryModel'] = Relationship(
        back_populates='user',
    )


class TicketsModel(Tickets, table=True):
    __tablename__ = 'tickets'

    creator: "UserModel" = Relationship(
        back_populates="created_tickets",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.creator_id"
        }
    )

    assigned_to: "UserModel | None" = Relationship(
        back_populates="assigned_tickets",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.assigned_to_id"
        }
    )

    updated_by: "UserModel | None" = Relationship(
        back_populates="updated_tickets",
        sa_relationship_kwargs={
            "foreign_keys": "TicketsModel.updated_by"
        }
    )
    comments: list['CommentsModel'] = Relationship(
        back_populates='ticket'
    )
    files: list['FilesModel'] = Relationship(
        back_populates='ticket',
        sa_relationship_kwargs={
            "foreign_keys": "FilesModel.ticket_id"
        }
    )
    history: list['TicketsHistoryModel'] = Relationship(
        back_populates='ticket'
    )


class CommentsModel(Comments, table=True):
    __tablename__ = 'comments'

    ticket: "Tickets" = Relationship(
            back_populates='comments'
        )
    user: "UserModel" = Relationship(
        back_populates='comments'
    )

    updated_by: "UserModel | None" = Relationship(
        back_populates="updated_comments",
        sa_relationship_kwargs={
            "foreign_keys": "CommentsModel.updated_by"
        }
    )


class CategoriesModel(Categories, table=True):
    __tablename__ = 'categories'

class FilesModel(Files, table=True):
    __tablename__ = 'files'

    ticket: "TicketsModel" = Relationship(
        back_populates='files'
    )
    uploaded_by: "UserModel" = Relationship(
        back_populates='uploaded_files'
    )

class TicketsHistoryModel(TicketsHistory, table=True):
    __tablename__='tickets_history'
    ticket: "TicketsModel" = Relationship(
        back_populates="history"
    )

    user: "UserModel" = Relationship(
        back_populates="tickets_history"
    )
    