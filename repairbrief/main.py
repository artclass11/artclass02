from datetime import date
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from repairbrief.models import RepairOffer
from repairbrief.requirements import get_form_requirements
from repairbrief.service import build_preview

app = FastAPI(title="RepairBrief API", version="0.1.0")
WEB_ROOT = Path(__file__).resolve().parent.parent / "web"
app.mount("/assets", StaticFiles(directory=WEB_ROOT), name="assets")


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self'; style-src 'self'; "
        "img-src 'self'; connect-src 'self'; base-uri 'none'; "
        "form-action 'self'; frame-ancestors 'none'"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )
    response.headers["Cache-Control"] = "no-store"
    return response


@app.exception_handler(RequestValidationError)
async def request_validation_error(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    errors = [
        {
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"],
        }
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": errors})


@app.get("/", include_in_schema=False)
async def home() -> FileResponse:
    return FileResponse(WEB_ROOT / "index.html")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy", "project": "repairbrief"}


@app.get("/api/v1/form-requirements")
async def form_requirements() -> dict[str, Any]:
    return get_form_requirements()


@app.post("/api/v1/repair-offers/preview")
async def repair_offer_preview(offer: RepairOffer) -> dict[str, Any]:
    return build_preview(offer, issued_on=date.today())


@app.get("/api/v1/info")
async def info() -> dict[str, str]:
    return {
        "name": "RepairBrief",
        "series": "ArtClass 99 · 02",
        "commercial_license": "https://www.instagram.com/amormagics/",
    }
