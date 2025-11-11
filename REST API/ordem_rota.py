from fastapi import APIRouter

ordem_rota = APIRouter(prefix="/pedidos", tags=["pedidos"])

@ordem_rota.get("/l")
async def pedidos():
    """
    Essa é a rota padrão de pedidos do sistema. Todas as rotas dos pedidos precisam de autenticação
    """ 

    return {"mensagem":"Você acessou a rota de pedidos"}

