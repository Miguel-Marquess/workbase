from fastapi import FastAPI
from workbase.api.routes import users, auth
from workbase.core.exceptions.handlers import auth as auth_exceptions
from workbase.repositories.database import engine
from contextlib import asynccontextmanager

def add_routers(list_routers: list, app: FastAPI) -> None:
    for router in list_routers:
        app.include_router(router)

def add_handler_exception(
        list_exceptions_handlers: list[dict], app: FastAPI
    ) -> None:
    for dictionary in list_exceptions_handlers:
        for exc, handler in dictionary.items():
            print(exc, handler)
            app.add_exception_handler(exc, handler)

routers = [users.router, auth.router]
handlers_exceptions = [auth_exceptions.auth_exceptions_handlers]

@asynccontextmanager
async def life_span(app: FastAPI):
    print('Inicializando aplicação')

    yield

    print('Encerrando aplicação')
    await engine.dispose()

app = FastAPI(
    title='WorkBase',
    description='Sistema de gerenciamento de chamados',
    version='0.1.0',
    lifespan=life_span
)

add_handler_exception(handlers_exceptions, app)
add_routers(routers, app)

@app.get('/')
async def home():
    return {"message": "Bem vindo a nossa aplicação"}