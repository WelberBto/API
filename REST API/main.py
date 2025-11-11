from fastapi import FastAPI

app = FastAPI()

from aut_rota import aut_rota
from ordem_rota import ordem_rota

app.include_router(aut_rota)
app.include_router(ordem_rota)

#Para roda o código execurtar no terminal: uvicorn main:app --reload