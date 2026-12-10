from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from .ocr.router import router as ocr_router

app = FastAPI(title="DdddOcr API")
app.include_router(ocr_router)
DEMO_PAGE = (Path(__file__).parent / "templates" / "index.html").read_text("utf-8")


@app.get("/", include_in_schema=False)
async def demo():
    return HTMLResponse(DEMO_PAGE)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
