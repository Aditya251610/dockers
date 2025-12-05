from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/users")
async def proxy_users():
    async with httpx.AsyncClient() as client:
        response = await client.get("http://user-service:8001/users")
        return response.json()
