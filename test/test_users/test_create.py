import uuid
from http import HTTPStatus
from typing import Any

import pytest
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from test.conftest import (
    UserCreateFactory,
    UserFactory,
    serialize_user,
    serialize_user_create,
    serialize_users,
)
from workbase.core.enums import Role
from workbase.core.security import verify_password
from workbase.models.db_models import UserModel

pytestmark = pytest.mark.asyncio


async def _get_user_by_email(session_factory: Any, email: str) -> UserModel | None:
    async with session_factory() as session:
        result = await session.execute(
            select(UserModel)
            .options(selectinload(UserModel.tickets))
            .where(UserModel.email == email)
        )
        return result.scalar_one_or_none()


def _has_error_for_field(body: dict[str, Any], field: str) -> bool:
    return any(error['loc'][-1] == field for error in body['detail'])


def test_serializers_format_user_as_public_json():
    user = UserFactory.build()

    serialized = serialize_user(user)

    assert serialized['id'] == str(user.id)
    assert isinstance(serialized['id'], str)
    assert isinstance(serialized['created_at'], str)
    assert isinstance(serialized['updated_at'], str)
    assert serialized['name'] == user.name
    assert serialized['email'] == user.email
    assert 'password' not in serialized
    assert serialize_users([user]) == [serialized]


async def test_create_user_returns_201_with_public_data(client, session_factory):
    user_data = UserCreateFactory.build()
    payload = serialize_user_create(user_data)

    response = await client.post('/api/v1/users/', json=payload)

    assert response.status_code == HTTPStatus.CREATED
    body = response.json()
    assert body['name'] == user_data.name
    assert body['email'] == user_data.email
    assert body['is_active'] is True
    assert uuid.UUID(body['id'])
    assert body['created_at']
    assert body['updated_at']
    assert 'password' not in body

    stored = await _get_user_by_email(session_factory, user_data.email)
    assert stored is not None
    assert serialize_user(stored) == body


@pytest.mark.parametrize(
    ('field', 'invalid_value'),
    [
        ('name', 'Ana'),
        ('name', 'x' * 51),
        ('name', None),
        ('name', 12345),
        ('email', None),
        ('email', ['email@example.com']),
        ('password', None),
    ],
)
async def test_create_user_rejects_invalid_field_values(
    client,
    session_factory,
    field: str,
    invalid_value: Any,
):
    user_data = UserCreateFactory.build()
    payload = serialize_user_create(user_data)
    payload[field] = invalid_value

    response = await client.post('/api/v1/users/', json=payload)

    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
    assert _has_error_for_field(response.json(), field)
    assert await _get_user_by_email(session_factory, user_data.email) is None


@pytest.mark.parametrize('missing_field', ['name', 'email', 'password'])
async def test_create_user_rejects_missing_required_fields(
    client,
    session_factory,
    missing_field: str,
):
    user_data = UserCreateFactory.build()
    payload = serialize_user_create(user_data)
    payload.pop(missing_field)

    response = await client.post('/api/v1/users/', json=payload)

    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
    assert _has_error_for_field(response.json(), missing_field)
    assert await _get_user_by_email(session_factory, user_data.email) is None


async def test_create_user_stores_password_as_hash(client, session_factory):
    user_data = UserCreateFactory.build()
    payload = serialize_user_create(user_data)

    response = await client.post('/api/v1/users/', json=payload)

    assert response.status_code == HTTPStatus.CREATED
    assert 'password' not in response.json()

    stored = await _get_user_by_email(session_factory, user_data.email)
    assert stored is not None
    assert stored.password != user_data.password
    assert stored.password.startswith('$argon2')
    assert verify_password(user_data.password, stored.password)


async def test_create_user_e2e_persists_valid_user_in_database(
    client,
    session_factory,
):
    user_data = UserCreateFactory.build()
    payload = serialize_user_create(user_data)

    response = await client.post('/api/v1/users/', json=payload)

    assert response.status_code == HTTPStatus.CREATED
    body = response.json()

    async with session_factory() as session:
        result = await session.execute(
            select(UserModel)
            .options(selectinload(UserModel.tickets))
            .where(
                UserModel.id == uuid.UUID(body['id']),
                UserModel.email == user_data.email,
            )
        )
        stored = result.scalar_one_or_none()

    assert stored is not None
    assert stored.id == uuid.UUID(body['id'])
    assert stored.name == user_data.name
    assert stored.email == user_data.email
    assert stored.role == Role.USER
    assert stored.is_active is True
    assert verify_password(user_data.password, stored.password)
    assert serialize_users([stored]) == [body]
