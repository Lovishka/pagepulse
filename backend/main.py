from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from bs4 import BeautifulSoup
import httpx
import time
from utils import (
    get_title,
    get_meta_description,
    get_h1_count,
    get_images_missing_alt,
    get_word_count,
)

app = FastAPI(title="Page Pulse API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AuditRequest(BaseModel):
    url: HttpUrl


@app.get("/")
def home():
    return {"message": "Page Pulse API is running!"}


@app.post("/audit")
async def audit_page(request: AuditRequest):
    start_time = time.time()

    try:
        response = httpx.get(
            str(request.url),
            timeout=10,
            follow_redirects=True,
            headers={
                "User-Agent": "Mozilla/5.0 (PagePulseBot)"
            }
        )

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Request timed out."
        )

    except httpx.RequestError as e:
        raise HTTPException(
            status_code=502,
            detail=f"Unable to reach website: {str(e)}"
        )

    end_time = time.time()
    response_time = round((end_time - start_time) * 1000)

    content_type = response.headers.get("Content-Type", "")

    if "text/html" not in content_type.lower():
        raise HTTPException(
            status_code=415,
            detail="The URL does not return an HTML page."
        )

    soup = BeautifulSoup(response.text, "html.parser")

    title = get_title(soup)

    meta_description = get_meta_description(soup)

    h1_count = get_h1_count(soup)

    images_missing_alt = get_images_missing_alt(soup)

    word_count = get_word_count(soup)

   
    
   
    return {
        "url": str(request.url),
        "status": response.status_code,
        "response_time_ms": response_time,
        "title": title,
        "meta_description": meta_description,
        "h1_count": h1_count,
        "images_missing_alt": images_missing_alt,
        "word_count": word_count,
    }