from fastapi import FastAPI
app = FastAPI()

from pydantic import BaseModel

@app.get("/add")
def add(a:int,b:int):
    return a+b
print(add(2,3))

class subtractmodel(BaseModel):
    a:int
    b:int


def subtract(a:int,b:int):
    return a-b

@app.post("/subtract")
def subtract_number(model:subtractmodel):
    return subtract(model.a, model.b)