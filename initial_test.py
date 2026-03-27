# from fastapi import FastAPI

# app = FastAPI()

# items = [
#     {"id": 1, "name": "Item 1"},
#     {"id": 2, "name": "Item 2"},
#     {"id": 3, "name": "Item 3"},
#     {"id": 4, "name": "Item 4"},
#     {"id": 5, "name": "Item 5"},
# ]


# @app.get("/health")
# def health_check():
#     return {"status": "ok"}


# @app.get("/items")
# def read_items():
#     return items


# @app.get("/items/{item_id}")
# def read_item(item_id: int):
#     for item in items:
#         if item["id"] == item_id:
#             return item
#     return {"error": "Item not found"}


# @app.get("/items/")
# def read_few_items(skip: int = 0, limit: int = 2):
#     return {"skip": skip, "limit": limit}


# @app.post("/items")
# def create_item(item: dict):
#     new_id = max(item["id"] for item in items) + 1
#     item["id"] = new_id
#     items.append(item)
#     return item
