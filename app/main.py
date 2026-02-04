from fastapi import FastAPI
from .router import auth

app=FastAPI(title="Tasbir Api",description="Backend for this webapp")
app.include_router(auth.router)

@app.get("/",include_in_schema=False)
async def root():
    return {
        "message": "Welcome to LensClick API",
        "docs": "/docs",
        "status": "online"
    }