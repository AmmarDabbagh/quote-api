from pydantic import BaseModel, EmailStr
from typing import List, Optional

class Client(BaseModel):
    name: str
    contact: EmailStr
    lang: str  # "en" or "ar"

class Item(BaseModel):
    sku: str
    qty: int
    unit_cost: float
    margin_pct: float

class QuoteRequest(BaseModel):
    client: Client
    currency: str
    items: List[Item]
    delivery_terms: str
    notes: Optional[str] = None

class QuoteLine(BaseModel):
    sku: str
    qty: int
    unit_cost: float
    margin_pct: float
    line_total: float

class QuoteResponse(BaseModel):
    lines: List[QuoteLine]
    grand_total: float
    email_draft: str
