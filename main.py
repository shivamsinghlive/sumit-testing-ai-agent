"""Tiny FastAPI app used for debugging and documentation exercises."""

from fastapi import FastAPI, HTTPException

from schemas import Item, ItemCreate
from store import ITEMS, add_item, average_price, get_item

app = FastAPI(title="Tiny Debug App")


@app.get("/")
def read_root():
    return {"message": "Tiny FastAPI app"}


@app.get("/health")
def healthcheck():
    return {"status": "ok", "count": len(records)}


@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
    """Return one item from the in-memory list."""
    item = get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=Item)
def create_item(payload: ItemCreate):
    return add_item(payload)


@app.get("/stats")
def stats():
    return {"average_price": average_price(ITEMS)}
