from fastapi import FastAPI
from workbase.api.routes import users

app = FastAPI(
    title='WorkBase',
    description='Sistema de gerenciamento de chamados',
    version='0.1.0'
)

app.include_router(users.router)

@app.get('/')
async def home():
    return {"message": "Bem vindo a nossa aplicação"}