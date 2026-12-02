from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# -------------------------
# Data Models
# -------------------------

class UserCreate(BaseModel):
    name: str
    email: str
    age: int


class UserReplace(BaseModel):
    name: str
    email: str
    age: int


class UserPatch(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None


# -------------------------
# Temporary In-Memory Data
# -------------------------

users = {
    1: {
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "age": 25
    },
    2: {
        "name": "Amit",
        "email": "amit@gmail.com",
        "age": 28
    }
}


# -------------------------
# GET: Retrieve all users
# -------------------------

@app.get("/users")
def get_users():
    return users


# GET: Retrieve one user

@app.get("/users/{user_id}")
def get_user(user_id: int):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    return users[user_id]


# -------------------------
# POST: Create a new user
# -------------------------

@app.post("/users", status_code=201)
def create_user(user: UserCreate):

    new_id = max(users.keys(), default=0) + 1

    users[new_id] = user.model_dump()

    return {
        "message": "User created successfully",
        "user_id": new_id,
        "user": users[new_id]
    }


# -------------------------
# PUT: Replace an existing user
# -------------------------

@app.put("/users/{user_id}")
def replace_user(user_id: int, user: UserReplace):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    users[user_id] = user.model_dump()

    return {
        "message": "User replaced successfully",
        "user": users[user_id]
    }


# -------------------------
# PATCH: Partially update a user
# -------------------------

@app.patch("/users/{user_id}")
def update_user(user_id: int, user: UserPatch):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user.model_dump(exclude_unset=True)

    users[user_id].update(update_data)

    return {
        "message": "User updated successfully",
        "user": users[user_id]
    }


# -------------------------
# DELETE: Remove a user
# -------------------------

@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    deleted_user = users.pop(user_id)

    return {
        "message": "User deleted successfully",
        "user": deleted_user
    }
