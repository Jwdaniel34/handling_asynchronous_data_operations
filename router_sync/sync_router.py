from fastapi import APIRouter
import time

sync_router = APIRouter()


@sync_router.get("/sync")
def read_sync():
    time.sleep(2)

    return {"message": "Synchrounouns blocking endpoint",
            }
