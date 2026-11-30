import os
from fastapi import FastAPI, HTTPException
import redis

app = FastAPI(title="DevOps Counter API")

def get_redis() -> redis.Redis:
    return redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        decode_responses=True,
    )

@app.get("/health")
def health():
    try:
        r = get_redis()
        r.ping()
        return {"status": "ok", "redis": "connected"}
    except redis.RedisError as exc:
        raise HTTPException(status_code=503, detail=f"Redis unavailable: {exc}")

@app.post("/hits")
def increment_hits():
    r = get_redis()
    count = r.incr("hits")
    return {"hits": count}

@app.get("/hits")
def get_hits():
    r = get_redis()
    count = int(r.get("hits") or 0)
    return {"hits": count}
