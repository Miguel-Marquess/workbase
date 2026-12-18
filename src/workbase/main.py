from fastapi import FastAPI

app = FastAPI(
    title='WorkBase',
    description='Sistema de gerenciamento de chamados',
    version='0.1.0'
)

@app.get('/')
async def home():
    return {"message": "Bem vindo a nossa aplicação"}