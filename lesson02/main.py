from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FASTAPI Lab"}

@app.get("/about")
def about():
    return {
        "course": "FastAPI Lab",
        "lesson": 2,
        "author": "Tzechung Kao"
    }

@app.get("/hello")
def hello():
    return {
        "message": "Hello, FastAPI!"
    }

@app.get("/ads")
def ads():
    return {
        "ads": 500
    }

@app.get("/products")
def products():
    return {
        "products": 80
    }

@app.get("/status")
def status():
    return {
        "status": "running",
        "version": "1.0"
    }