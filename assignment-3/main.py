from contextlib import asynccontextmanager

from fastapi import FastAPI, Response

from database import get_master, get_masters, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/masters")
def list_masters(specialization: str | None = None):
    return get_masters(specialization)


@app.get("/masters/{master_id}")
def master_info(master_id: int):
    master = get_master(master_id)
    if master is None:
        return Response(content="Not Found", status_code=404)
    return master
