from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "OpenClaw running"}

@app.get("/run")
def run_task():
    return {"message": "Task executed"}