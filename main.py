from fastapi import FastAPI
from database import database, engine, metadata
from models import results
from schemas import InputData
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React local dev
        "http://frontend:3000",   # Dockerized React (if needed)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables on startup
@app.on_event("startup")
async def startup():
    await database.connect()
    metadata.create_all(engine)

# Close connection on shutdown
@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.post("/process/")
async def process_data(data: InputData):
    query = results.insert().values(
        text=data.text,
        bool1=data.bool1,
        bool2=data.bool2,
    )
    last_record_id = await database.execute(query)
    return {
        "status": "success",
        "data": data.dict(),
        "id": last_record_id,
    }
