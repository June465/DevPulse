from fastapi import FastAPI
from database import engine, Base
import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DevPulse API")

@app.get("/")
def read_root():
    return {"status": "online", "message": "DevPulse API and Database connected"}
