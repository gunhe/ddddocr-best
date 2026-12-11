import uvicorn
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html

from .config import settings
from .ocr.demo.router import demo_router
from .ocr.router import router as ocr_router

API_PREFIX = settings.API_PATH.rstrip("/")

app = FastAPI(
    title="验证码图像识别工具", docs_url=None, debug=settings.APP_DEBUG
)
app.include_router(ocr_router, prefix=API_PREFIX)
app.include_router(demo_router)


@app.get("/docs", include_in_schema=False)
async def docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " UI",
        swagger_ui_parameters={"defaultModelsExpandDepth": -1},
    )


if __name__ == "__main__":
    uvicorn.run(app, host=settings.APP_HOST, port=settings.APP_PORT)
