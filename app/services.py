from decimal import Decimal, ROUND_HALF_UP
from app.schemas import QuoteRequest, QuoteResponse, QuoteLine

def process_quote(req: QuoteRequest) -> QuoteResponse:
    lines = []
    grand_total = Decimal('0.00')

    for item in req.items:
        unit = Decimal(str(item.unit_cost))
        margin = Decimal(str(item.margin_pct)) / Decimal('100')
        qty = Decimal(str(item.qty))

        line_total = (unit * (1 + margin) * qty).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP
        )
        grand_total += line_total

        lines.append(QuoteLine(
            sku=item.sku,
            qty=item.qty,
            unit_cost=float(unit),
            margin_pct=float(item.margin_pct),
            line_total=float(line_total)
        ))

    grand_total = float(grand_total)
    draft = f"Dear {req.client.name}, Total: {grand_total} {req.currency}"

    if req.client.lang.lower() == "ar":
        draft = f"عزيزي {req.client.name}, الإجمالي: {grand_total} {req.currency}"

    return QuoteResponse(lines=lines, grand_total=grand_total, email_draft=draft)
