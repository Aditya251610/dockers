from fastapi import FastAPI

app = FastAPI()

@app.get("/profile/{username}")
def get_profile(username: str):
    # simple mock profile
    return {
        "username": username,
        "bio": f"Hello, I'm {username}.",
        "company": "ExampleCorp",
        "last_login": "2025-12-01T10:10:00Z"
    }
