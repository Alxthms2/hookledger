from fastapi import FastAPI, Request

app = FastAPI(title="HookLedger")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/webhooks/{provider}", status_code=202)
async def receive_webhook(provider: str, request: Request):
    body = await request.body()
    return {"provider": provider, "size": len(body)}