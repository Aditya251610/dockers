from fastapi import FastAPI
import redis
import psycopg2

app = FastAPI()

@app.get("/ping")
def ping():
    return {"msg": "pong"}
