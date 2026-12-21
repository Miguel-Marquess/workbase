from fastapi import FastAPI
from workbase.api.routes import users, auth

app = FastAPI(
    title='WorkBase',
    description='Sistema de gerenciamento de chamados',
    version='0.1.0'
)

app.include_router(users.router)
app.include_router(auth.router)

@app.get('/')
async def home():
    return {"message": "Bem vindo a nossa aplicação"}