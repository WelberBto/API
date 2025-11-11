from fastapi import APIRouter

aut_rota = APIRouter(prefix="/aut", tags=["aut"])

@aut_rota.get("/")
async def autenticar():
    """
    Essa é a rota padrão de autenticação do sistema
    """ 
    return{"mensagem": "Você acessou a rota padrão de autenticação", "autenticado": False }