from fastapi import FastAPI, Header, HTTPException
import httpx
import os

app = FastAPI()

AUTH_URL = "http://auth-service:8002/validate"
USER_URL = "http://user-service:8001/users"
PROFILE_URL = "http://profile-service:8003/profile"

@app.get("/aggregate/{username}")
async def aggregate(username: str, authorization: str = Header(None)):
    # 1) Basic header validation
    if authorization is None:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    # 2) validate token with auth-service
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            res = await client.get(AUTH_URL, headers={"Authorization": authorization})
        except Exception as e:
            raise HTTPException(status_code=503, detail="Auth service unreachable")

    if res.status_code != 200:
        # forward the error code from auth-service (401/403)
        raise HTTPException(status_code=res.status_code, detail=res.json().get("detail", "Unauthorized"))

    auth_data = res.json()
    # 3) fetch user basic info
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            user_res = await client.get(f"{USER_URL}/{username}")
            profile_res = await client.get(f"{PROFILE_URL}/{username}")
        except Exception:
            raise HTTPException(status_code=503, detail="Downstream service unreachable")

    if user_res.status_code != 200 or profile_res.status_code != 200:
        raise HTTPException(status_code=502, detail="Bad response from downstream")

    user = user_res.json()
    profile = profile_res.json()

    # 4) merge and return
    return {
        "username": username,
        "authenticated_as": auth_data.get("username"),
        "basic": user,
        "profile": profile
    }
