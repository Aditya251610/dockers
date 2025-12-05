from fastapi import FastAPI, HTTPException, Header
import jwt

SECRET = "mysecret"

app = FastAPI()

# 1️⃣ simulate login (returns JWT)
@app.post("/login")
def login(username: str):
    token = jwt.encode({"username": username}, SECRET, algorithm="HS256")
    return {"token": token}

# 2️⃣ validate token
@app.get("/validate")
def validate_token(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    try:
        token = authorization.replace("Bearer ", "")
        data = jwt.decode(token, SECRET, algorithms=["HS256"])
        return {"valid": True, "username": data["username"]}

    except Exception:
        raise HTTPException(status_code=403, detail="Invalid token")
