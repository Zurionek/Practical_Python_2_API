from fastapi import FastAPI, HTTPException
import math

app = FastAPI()

@app.get("/add")
def add(a:float, b:float):
    return {"result":a + b}

@app.get("/subtract")
def subtract(a:float, b:float):
    return {"result": a - b}

@app.get("/multiply")
def multiply(a:float, b:float):
    return {"result": a * b}

@app.get("/divide")
def divide(a:float, b:float):
    if b == 0:
        raise HTTPException(status_code = 400, detail = "Division by zero is not allowed")
    return{"result": a / b}

@app.get("/power")
def power(a:float, b:float):
    return {"result":a ** b}

@app.get("/sin")
def sine(a: float):
    return {"result": math.sin(a)}

@app.get("/cos")
def cosine(a:float):
    return {"result": math.cos(a)}