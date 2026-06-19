# app/router.py

from starlette.routing import Mount
from starlette.staticfiles import StaticFiles
from app.routes import web, master
from app.config import BASE_DIR

routes = [
    Mount(
        "/static",
        app=StaticFiles(directory=str(BASE_DIR / "web" / "static")),
        name="static"
    ),

    # Más específicas primero
    Mount("/master", routes=master.routes),

    # La raíz siempre al final
    Mount("/", routes=web.routes, name="web"),
]