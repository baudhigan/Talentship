from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome!"
    }

@app.get("/greet")
def greet(name: str = "Friend"):
    return {
        "message": f"Hii {name}! Welcome to the Company"
    }

# using Path Parameter

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {
        "item_id": item_id,
        "message": "Item Found"
    }

# Using Query Parameter

@app.get("/items")
def get_items(name: str, price: int):
    return {
        "item_name": name,
        "item_price": price
    }

@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {"id": user_id}