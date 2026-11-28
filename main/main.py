from fastapi import FastAPI

from router_async.async_router import async_router
from router_sync.sync_router import sync_router

app = FastAPI()

app.include_router(sync_router)
app.include_router(async_router)





