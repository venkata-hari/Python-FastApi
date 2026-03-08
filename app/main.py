from fastapi import FastAPI
from app.routes.user import router
app = FastAPI(title="FastAPI Example")
app.include_router(router, prefix="/api/v1/users", tags=["Users"])
