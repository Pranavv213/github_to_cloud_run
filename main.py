from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    print("Hare Krishna")
    return {"message": "Hare Krishna"}