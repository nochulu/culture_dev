import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import httpx

app = FastAPI(title="Order Service")

PRODUCT_SERVICE_URL  = os.getenv("PRODUCT_SERVICE_URL",  "http://product-service:8000")
DISCOUNT_SERVICE_URL = os.getenv("DISCOUNT_SERVICE_URL", "http://discount-service:8000")


class OrderItem(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)
    promo_code: Optional[str] = None


class OrderResponse(BaseModel):
    product_id: str
    quantity: int
    price: float
    subtotal: float
    discount_percent: float
    discount_amount: float
    total: float
    reason: str


@app.post("/orders", response_model=OrderResponse)
async def create_order(item: OrderItem):
    async with httpx.AsyncClient(timeout=3.0) as client:
        # получаем товар
        try:
            product_resp = await client.get(
                f"{PRODUCT_SERVICE_URL}/products/{item.product_id}"
            )
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail="product-service unavailable")

        if product_resp.status_code == 404:
            raise HTTPException(status_code=404, detail=f"Product '{item.product_id}' not found")

        product = product_resp.json()
        price = product["price"]

        # получаем скидку
        try:
            discount_resp = await client.post(
                f"{DISCOUNT_SERVICE_URL}/discounts/calculate",
                json={
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "price": price,
                    "promo_code": item.promo_code,
                },
            )
            discount_data = discount_resp.json()
            discount_percent = discount_data["discount_percent"]
            reason = discount_data["reason"]
        except httpx.ConnectError:
            discount_percent = 0.0
            reason = "No discount (discount-service unavailable)"

    subtotal = round(price * item.quantity, 2)
    discount_amount = round(subtotal * discount_percent / 100, 2)
    total = round(subtotal - discount_amount, 2)

    return OrderResponse(
        product_id=item.product_id,
        quantity=item.quantity,
        price=price,
        subtotal=subtotal,
        discount_percent=discount_percent,
        discount_amount=discount_amount,
        total=total,
        reason=reason,
    )


@app.get("/health")
def health():
    return {"status": "ok"}
