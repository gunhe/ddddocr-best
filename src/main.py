from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .config import settings
from .ocr.router import router as ocr_router

API_PREFIX = settings.API_PATH.rstrip("/")

app = FastAPI(
    title="验证码图像识别工具", docs_url=None, debug=settings.APP_DEBUG
)
app.include_router(ocr_router, prefix=API_PREFIX)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
DEMO_PAGE = (
    (Path(__file__).parent / "templates" / "index.html")
    .read_text("utf-8")
    .replace("__API_PATH__", API_PREFIX)
)


@app.get("/docs", include_in_schema=False)
async def docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " UI",
        swagger_ui_parameters={"defaultModelsExpandDepth": -1},
    )


@app.get("/", include_in_schema=False)
async def demo():
    return HTMLResponse(DEMO_PAGE)


if __name__ == "__main__":
    uvicorn.run(app, host=settings.APP_HOST, port=settings.APP_PORT)
