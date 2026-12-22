from __future__ import annotations

import os
import uuid
from collections.abc import AsyncGenerator, Iterable
from typing import Any

import factory
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from workbase.core.base_models.mixins import get_current_time
from workbase.core.enums import Role
from workbase.core.security import get_password_hash
from workbase.core.settings import Settings
from workbase.main import app
from workbase.models.db_models import UserModel
from workbase.repositories.database import get_session
from workbase.schemas.users import UserCreate, UserPublic

DEFAULT_PASSWORD = 'Senha@Forte123'
TEST_EMAIL_PREFIX = 'usuario.teste.'


class UserFactory(factory.Factory):
    """Gera instâncias de UserModel prontas para persistência, com senha em hash."""

    class Meta:
        model = UserModel

    id = factory.LazyFunction(uuid.uuid4)
    name = factory.Sequence(lambda n: f'Usuario Teste {n:04d}')
    email = factory.Sequence(lambda n: f'{TEST_EMAIL_PREFIX}{n:04d}@example.com')
    password = factory.LazyAttribute(lambda _: get_password_hash(DEFAULT_PASSWORD))
    role = Role.USER
    is_active = True
    created_at = factory.LazyFunction(get_current_time)
    updated_at = factory.LazyFunction(get_current_time)


class UserCreateFactory(factory.Factory):
    """Gera payloads UserCreate válidos para a rota de criação de usuário."""

    class Meta:
        model = UserCreate

    name = factory.Sequence(lambda n: f'Usuario Teste {n:04d}')
    email = factory.Sequence(lambda n: f'{TEST_EMAIL_PREFIX}{n:04d}@example.com')
    password = DEFAULT_PASSWORD


def serialize_user(user: UserModel | UserPublic) -> dict[str, Any]:
    """Serializa um usuário para o formato público da API, sem expor a senha."""
    return UserPublic.model_validate(user).model_dump(mode='json')


def serialize_users(users: Iterable[UserModel]) -> list[dict[str, Any]]:
    """Serializa uma coleção de usuários para o formato público da API."""
    return [serialize_user(user) for user in users]


def serialize_user_create(user: UserCreate) -> dict[str, Any]:
    """Serializa o schema de criação para um payload JSON enviável à API."""
    return user.model_dump(mode='json')


def _resolve_test_database_url() -> str:
    raw_url = os.getenv('TEST_DATABASE_URL') or Settings().DATABASE_URL
    url = make_url(raw_url)

    if not url.drivername.startswith('postgresql'):
        raise RuntimeError('Os testes precisam de um banco PostgreSQL.')

    if os.getenv('TEST_DATABASE_URL') is None:
        url = url.set(database=f'{url.database}_test')

    if not (url.database or '').endswith('_test'):
        raise RuntimeError(
            "Use um banco de teste com o sufixo '_test' "
            'para proteger o banco de desenvolvimento.'
        )

    return url.render_as_string(hide_password=False)


@pytest.fixture(scope='session')
def test_database_url() -> str:
    return _resolve_test_database_url()


@pytest.fixture(scope='session', autouse=True)
def prepare_test_database(test_database_url: str) -> None:
    """Cria o banco e a tabela de usuários usados nos testes, se ainda não existirem."""
    url = make_url(test_database_url)
    admin_engine = create_engine(
        url.set(database='postgres'),
        isolation_level='AUTOCOMMIT',
    )

    with admin_engine.connect() as connection:
        exists = connection.execute(
            text('SELECT 1 FROM pg_database WHERE datname = :name'),
            {'name': url.database},
        ).scalar()
        if not exists:
            connection.execute(text(f'CREATE DATABASE "{url.database}"'))

    admin_engine.dispose()

    test_engine = create_engine(test_database_url)
    SQLModel.metadata.create_all(bind=test_engine, checkfirst=True)
    test_engine.dispose()


@pytest_asyncio.fixture
async def db_engine(test_database_url: str) -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(test_database_url, poolclass=NullPool)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def session_factory(
    db_engine: AsyncEngine,
) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(
        db_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )


@pytest_asyncio.fixture(autouse=True)
async def clean_test_users(db_engine: AsyncEngine) -> AsyncGenerator[None, None]:
    """Remove apenas usuários gerados pelos testes, mantendo o banco de teste limpo."""
    query = text('DELETE FROM users WHERE email LIKE :pattern')
    pattern = f'{TEST_EMAIL_PREFIX}%@example.com'

    async def clean() -> None:
        async with db_engine.begin() as connection:
            await connection.execute(query, {'pattern': pattern})

    await clean()
    yield
    await clean()


@pytest_asyncio.fixture
async def client(
    session_factory: async_sessionmaker[AsyncSession],
) -> AsyncGenerator[AsyncClient, None]:
    async def override_get_session() -> AsyncGenerator[AsyncSession, None]:
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url='http://test') as test_client:
        yield test_client

    app.dependency_overrides.clear()
