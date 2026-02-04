from fastapi import FastAPI

app=FastAPI(title="Tasbir Api",description="Backend for this webapp")

@app.get("/")
async def root():
    return {
        "message": "Welcome to LensClick API",
        "docs": "/docs",
        "status": "online"
    }