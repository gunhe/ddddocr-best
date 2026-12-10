import uvicorn
from fastapi import FastAPI

from .ocr.router import router as ocr_router

app = FastAPI(title="DdddOcr API")
app.include_router(ocr_router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
