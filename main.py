from fastapi import FastAPI, Response
import random

app = FastAPI()

# Each "action" has a different chance of returning 200
PROBS = {"a": 0.70, "b": 0.45, "c": 0.85}

@app.get("/")
def root():
    return {"message": "ok"}

@app.get("/call/{which}")
def call(which: str, response: Response):
    p = PROBS.get(which, 0.10)

    if random.random() < p:
        response.status_code = 200
        return {"which": which, "ok": True}

    # simulate rate limiting sometimes
    if random.random() < 0.2:
        response.status_code = 429
        return {"which": which, "ok": False, "reason": "rate_limited"}

    response.status_code = 500
    return {"which": which, "ok": False, "reason": "server_error"}