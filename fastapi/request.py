# Request Model

from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()


@app.post("/items/")
async def create_item(item: Item):
    return item

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id, **item.model_dump()}

# status code 100-199 - info
# 200-299 - successful
# 300-399 - redirection
# 400-499 - client error
# 500-599 - server error

# Response Model

@app.post("/user/", response_model=UserOut)
async def create_user(user: UserIn) -> Any:
    return user

@app.post("/user/")
async def create_user(user: UserIn) -> UserIn:
    return user