from fastapi import FastAPI, Header, HTTPException
import httpx

app = FastAPI()

AUTH_URL = "http://auth-service:8002/validate"
USER_URL = "http://user-service:8001/users"

@app.get("/users")
async def proxy_users(authorization: str = Header(None)):
    
    # 1️⃣ validate token with auth-service
    async with httpx.AsyncClient() as client:
        res = await client.get(AUTH_URL, headers={"Authorization": authorization})
        
        if res.status_code != 200:
            raise HTTPException(status_code=res.status_code, detail="Unauthorized")

    # 2️⃣ if valid → forward to user-service
    async with httpx.AsyncClient() as client:
        users = await client.get(USER_URL)
        return users.json()
