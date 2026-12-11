from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, Response

from ...config import settings

MODULE_DIR = Path(__file__).parent
DEMO_PAGE = (
    (MODULE_DIR / "templates" / "index.html")
    .read_text("utf-8")
    .replace("__API_PATH__", settings.API_PATH.rstrip("/"))
)
APP_CSS = (MODULE_DIR / "static" / "app.css").read_text("utf-8")

demo_router = APIRouter(include_in_schema=False)


@demo_router.get("/")
async def demo():
    return HTMLResponse(DEMO_PAGE)


@demo_router.get("/static/app.css")
async def app_css():
    return Response(APP_CSS, media_type="text/css")
