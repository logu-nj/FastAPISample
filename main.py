import uvicorn
from fastapi import FastAPI, HTTPException
from models import User

app = FastAPI()

users: list[User] = []


@app.get("/", response_model=list[User])
async def get_users():
    return users


@app.get("/user/{user_id}", response_model=User)
async def read_user(user_id: int):
    for u in users:
        if u.id == user_id:
            return u
    raise HTTPException(status_code=404, detail="User not found")


@app.post("/", response_model=User)
async def add_user(user: User):
    if(len(users) > 0):
        user.id = users[len(users)-1].id+1
    users.append(user)
    return user


@app.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user: User):
    for idx, u in enumerate(users):
        if u.id == user_id:
            users[idx] = user
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.delete("/{user_id}")
async def delete_user(user_id: int):
    for u in users:
        if u.id == user_id:
            users.remove(u)
            return {"message": f"User {user_id} deleted"}
    raise HTTPException(status_code=404, detail="User not found")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
