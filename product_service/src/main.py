from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Product Service")


class Product(BaseModel):
    id: str
    name: str
    price: float
    available: bool


PRODUCTS = {
    "pencil":   Product(id="pencil",   name="Pencil",   price=10.0,   available=True),
    "notebook": Product(id="notebook", name="Notebook", price=150.0,  available=True),
    "backpack": Product(id="backpack", name="Backpack", price=2500.0, available=False),
}


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: str):
    product = PRODUCTS.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product '{product_id}' was not found")
    return product


@app.get("/health")
def health():
    return {"status": "ok"}
