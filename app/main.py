from fastapi import FastAPI
from app.schemas import QuoteRequest, QuoteResponse
from app.services import process_quote

app = FastAPI(title="Quote API", version="1.0")

@app.get("/")
async def ping():
    return {"ok": True}

@app.post("/quote", response_model=QuoteResponse)
async def create_quote(request: QuoteRequest):
    """Create a quote, calculate totals and return a draft email."""
    return process_quote(request)
