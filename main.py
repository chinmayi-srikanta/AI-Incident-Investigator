from fastapi import FastAPI

app = FastAPI(title="AI Incident Investigator")


@app.get("/health")
def health():
    return {"status": "ok"}