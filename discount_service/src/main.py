from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Discount Service")


class DiscountRequest(BaseModel):
    product_id: str
    quantity: int
    price: float
    promo_code: Optional[str] = None


class DiscountResponse(BaseModel):
    discount_percent: float
    reason: str


@app.post("/discounts/calculate", response_model=DiscountResponse)
async def calculate_discount(req: DiscountRequest):
    if req.promo_code == "STUDENT10":
        return DiscountResponse(discount_percent=10.0, reason="Promo code STUDENT10 applied")
    if req.quantity >= 10:
        return DiscountResponse(discount_percent=15.0, reason="Volume discount")
    return DiscountResponse(discount_percent=0.0, reason="No discount")


@app.get("/health")
def health():
    return {"status": "ok"}
