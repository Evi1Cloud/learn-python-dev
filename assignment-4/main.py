from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status

from database import category_exists, create_service, init_db
from schemas import ServiceCreate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/services", status_code=status.HTTP_201_CREATED)
def add_service(payload: ServiceCreate):
    if not category_exists(payload.categoryId):
        raise HTTPException(status_code=404, detail="Category not found")

    return create_service(
        category_id=payload.categoryId,
        title=payload.title,
        desc=payload.desc,
        duration=payload.duration,
        price=payload.price,
    )
