from fastapi import FastAPI

from database import Base
from database import engine

from router import router

import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)