# app/routes/master.py
from starlette.routing import Route
from app.config import templates

async def master_login(request):
    return templates.TemplateResponse(
        request=request,
        name="master/login.html"
    )

async def master_panel(request):
    return templates.TemplateResponse(
        request=request,
        name="master/panel.html"
    )

routes = [
    Route("/login", endpoint=master_login, methods=["GET"]),
    Route("/panel", endpoint=master_panel, methods=["GET"], name="master_panel"),
]