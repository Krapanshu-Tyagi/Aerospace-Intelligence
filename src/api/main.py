from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Aerospace Predictive Intelligence API Running"}
