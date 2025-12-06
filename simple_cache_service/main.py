from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
from cache_manager import SimpleLMDBPersistentCache

# 3.1 Pydantic Models
class StoreRequest(BaseModel):
    key: str
    value: str

class StoreResponse(BaseModel):
    key: str
    status: str

class DataResponse(BaseModel):
    key: str
    value: str

class DeleteResponse(BaseModel):
    key: str
    status: str

# Global Cache Instance
global_cache: SimpleLMDBPersistentCache | None = None

# 3.2 Lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global global_cache
    global_cache = SimpleLMDBPersistentCache()
    yield
    # Shutdown
    if global_cache:
        global_cache.close()

# Initialize FastAPI App
app = FastAPI(lifespan=lifespan)

# 3.3 Endpoints
@app.post("/store", response_model=StoreResponse)
async def store_data(request: StoreRequest):
    if not global_cache:
        raise HTTPException(status_code=500, detail="Cache not initialized")
    
    global_cache.set_data(request.key, request.value)
    return StoreResponse(key=request.key, status="stored")

@app.get("/retrieve/{key}", response_model=DataResponse)
async def retrieve_data(key: str):
    if not global_cache:
        raise HTTPException(status_code=500, detail="Cache not initialized")

    value = global_cache.get_data(key)
    if value is None:
        raise HTTPException(status_code=404, detail="Data not found")
    
    return DataResponse(key=key, value=value)

@app.delete("/delete/{key}", response_model=DeleteResponse)
async def delete_data(key: str):
    if not global_cache:
        raise HTTPException(status_code=500, detail="Cache not initialized")

    deleted = global_cache.delete_data(key)
    if not deleted:
         raise HTTPException(status_code=404, detail="Data not found")
    
    return DeleteResponse(key=key, status="deleted")
