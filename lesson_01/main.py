from fastapi import FastAPI, HTTPException

app = FastAPI()

users = []

@app.post("/register")
def register(user: dict):
    for u in users:
        if u["username"] == user["username"]:
            raise HTTPException(status_code=400, detail="Username already registered")
    users.append(user)
    return {"message": "User registered successfully"}


@app.post("/login")
def login(user: dict):
    for u in users:
        if u["username"] == user["username"] and u["password"] == user["password"]:
            return {"message": "Login successful"}
    return {"message": "Invalid username or password"}


@app.post("/forgot-password")
def forgot_password(user: dict):
    for u in users:
        if u["username"] == user["username"]:
            u["password"] = user["password"]
            return {"message": "Password updated successfully"}
    return {"message": "User not found"}

@app.get("/users")
def get_users():
    return users
