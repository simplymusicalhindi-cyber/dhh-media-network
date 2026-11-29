import os
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="DHH Media Network - Terminated")

@app.get("/")
@app.get("/health")
@app.get("/healthz")
@app.get("/api/health/status")
def root():
    return {"status": "TERMINATED", "automation": False, "message": "All automation and publishing permanently disabled."}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 10000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)
