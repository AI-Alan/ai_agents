from fastapi import FastAPI

app = FastAPI(title = "Crypto AI Agent")


@app.get("/health")
def health():
    return {"ok": True}