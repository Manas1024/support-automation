from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.api import router
from app.config import settings

app = FastAPI(title=settings.APP_NAME, default_response_class=JSONResponse)
app.include_router(router)

@app.get("/health")
def health():
    return {"ok": True}
