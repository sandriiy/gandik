from fastapi import FastAPI

from app.config.settings import settings

app = FastAPI(title=settings.app_name)