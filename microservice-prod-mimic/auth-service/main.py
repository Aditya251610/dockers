from fastapi import FastAPI, Header, HTTPException
import jwt
from datetime import datetime, timedelta

SECRET = "replace_this_with_a_real_secret"  # change in real projects
ALGORITHM = "HS256"
TOKEN_TTL_MIN = 60

app = FastAPI()

@app.post("/login")
def login(username: str):
    expire = datetime.utcnow() + timedelta(minutes=TOKEN_TTL_MIN)
    token = jwt.encode({"sub": username, "exp": expire.timestamp()}, SECRET, algorithm=ALGORITHM)
    return {"token": token}

@app.get("/validate")
def validate_token(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing Authorization header")
    try:
        token = authorization.replace("Bearer ", "")
        payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
        return {"valid": True, "username": payload.get("sub")}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except Exception:
        raise HTTPException(status_code=403, detail="Invalid token")
