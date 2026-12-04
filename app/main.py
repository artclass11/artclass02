from fastapi import FastAPI

app = FastAPI(title="ArtClass MVP", version="0.1.0")


@app.get("/health")
async def health():
    return {"status": "healthy", "project": "artclass"}


@app.get("/api/v1/info")
async def info():
    return {
        "name": "ArtClass MVP",
        "series": "99",
        "commercial_license": "https://www.instagram.com/amormagics/",
    }
