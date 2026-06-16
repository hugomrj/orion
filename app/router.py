# app/router.py

from starlette.routing import Mount
from app.routes import web

routes = [

    # web.routes apunta a la lista que acabamos de crear arriba
    Mount("/", routes=web.routes, name="web"),

]