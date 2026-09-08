from fastapi import FastAPI
from pydantic import BaseModel
from github_api_explorer.github_client import get_user, get_user_repos


app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health/{status}")
def health_check(status: str):
    return {"status": status}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.get("/api/users/{username}")
def read_user(username: str):
    return get_user(username)

@app.get("/api/users/{username}/repos")
def read_user_repos(username: str):
    return get_user_repos(username)

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}