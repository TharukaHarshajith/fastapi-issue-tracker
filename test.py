from fastapi import FastAPI

app = FastAPI()

items = {
    "item1": {"id":1, "name": "apple", "price": 20},
    "item2": {"id":2, "name": "banana", "price": 15},
    "item3": {"id":3, "name": "orange", "price": 25}
}
@app.get("/health")
def health_check():
    return {"status": "Hi tharuka"}

@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items.values():
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@app.post("/items")
def create_item(item: dict):
    item_id = max(item["id"] for item in items.values()) + 1
    item["id"] = item_id
    items[f"item{item_id}"] = item
    return item