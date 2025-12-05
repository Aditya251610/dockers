from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{username}")
def get_user(username: str):
    # minimal example — in real life this reads DB
    return {
        "username": username,
        "id": 101,
        "email": f"{username}@example.com",
        "created_at": "2025-01-01T00:00:00Z"
    }

@app.get("/users")
def list_users():
    return [
        {"id": 101, "username": "aditya"},
        {"id": 102, "username": "ayushi"}
    ]
