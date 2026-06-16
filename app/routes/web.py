# app/routes/web.py
from starlette.routing import Route
from app.config import templates

# 1. Definimos la función de vista (ya la tenías)
async def login(request):
    return templates.TemplateResponse(request=request, name="login.html")


async def panel(request):
    return templates.TemplateResponse(request=request, name="panel.html")




# 2. CREA ESTA LISTA: Esto es lo que "web.routes" necesita encontrar
routes = [
    Route("/login", endpoint=login, methods=["GET"]),
    Route("/panel", endpoint=panel, name="panel"),
]


    