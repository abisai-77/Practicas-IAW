import os
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from .routers import carrito, comprobantes, orders, productos, web

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("API de Órdenes iniciada")
    yield
    logger.info("API de Órdenes detenida")


app = FastAPI(title="API de Órdenes", version="0.2.0", lifespan=lifespan)
app.include_router(orders.router)
app.include_router(web.router)
app.include_router(comprobantes.router)
app.include_router(carrito.router)
app.include_router(productos.router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.add_middleware(
    SessionMiddleware,
    secret_key=os.environ.get("SECRET_KEY", "solo-para-desarrollo-cambiar"),
    session_cookie="sesion_tienda",
    max_age=60 * 60 * 2,
    same_site="lax",
    https_only=False,
)
