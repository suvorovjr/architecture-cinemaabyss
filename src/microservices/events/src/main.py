import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.presentation.api import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router=router)


if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", reload=True)
