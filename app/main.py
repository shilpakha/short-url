# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from app.schemas import URLRequest, URLResponse, StatsResponse
from app.services import (
    create_short_url,
    get_long_url,
    increment_click,
    get_stats
)

app = FastAPI(title="Short URL Service")

@app.get("/")
def home():
    return {"message": "Short URL Service is running"}

# Create short URL
@app.post("/shorten", response_model=URLResponse)
def shorten_url(request: URLRequest):
    short_url = create_short_url(request.long_url)
    return {"short_url": short_url}

# Redirect
@app.get("/{short_code}")
def redirect(short_code: str):
    long_url = get_long_url(short_code)

    if not long_url:
        raise HTTPException(status_code=404, detail="URL not found")

    increment_click(short_code)
    return RedirectResponse(url=long_url)

# Stats endpoint
@app.get("/stats/{short_code}", response_model=StatsResponse)
def stats(short_code: str):
    data = get_stats(short_code)

    if not data:
        raise HTTPException(status_code=404, detail="URL not found")

    return StatsResponse(**data)