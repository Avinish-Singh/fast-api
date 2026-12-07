from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message" : "Hello User"}


@app.get('/about')
def about():
    return {"message" : "MediFlow is WebApp where we acan ease the medical facility"}

