from fastapi import FastAPI

app = FastAPI() # app variable will be an "instance" of the class FastAPI.

@app.get("/")
async def root():
    return {"message" : "CHECK THIS SHITZZZ"}