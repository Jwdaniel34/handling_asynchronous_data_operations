from fastapi import APIRouter
import asyncio

async_router = APIRouter()


@async_router.get("/async")
async def read_async():
    await asyncio.sleep(2)

    return {"message": "Asynchronous non-blocking endpoint"
            }
