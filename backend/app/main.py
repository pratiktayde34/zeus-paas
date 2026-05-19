from fastapi import FastAPI
from app.core.init_platform import init_platform
from app.routes.projects import router as projects_router

app = FastAPI()


@app.on_event("startup")
def startup_event():
    init_platform()


app.include_router(projects_router)


@app.get("/")
def root():
    return {"service": "zeus", "status": "running"}
