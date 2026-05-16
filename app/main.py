from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import engine
from app import models
from app.routes import router
from app.skill_routes import router as skill_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="StaffManage")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(router)
app.include_router(skill_router)
