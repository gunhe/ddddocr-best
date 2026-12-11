from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .ocr.router import router as ocr_router

app = FastAPI(title="DdddOcr API", docs_url=None)
app.include_router(ocr_router)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
DEMO_PAGE = (Path(__file__).parent / "templates" / "index.html").read_text("utf-8")


@app.get("/docs", include_in_schema=False)
async def docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        swagger_ui_parameters={"defaultModelsExpandDepth": -1},
    )


@app.get("/", include_in_schema=False)
async def demo():
    return HTMLResponse(DEMO_PAGE)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
