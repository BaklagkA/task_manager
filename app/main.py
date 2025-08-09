from fastapi import FastAPI
from . import models
from .database import engine
from .routers import task, user, auth
from .config import settings
from fastapi.middleware.cors import CORSMiddleware
settings.database_password



models.Base.metadata.create_all(bind=engine)

app = FastAPI()


app.include_router(task.router)
app.include_router(user.router)
app.include_router(auth.router)







