from fastapi import FastAPI
from app.routers import auth,toys,suppliers

app = FastAPI(title="FairToy API")

app.include_router(auth.router, prefix="/api")
app.include_router(toys.router, prefix="/api")
app.include_router(suppliers.router, prefix="/api")