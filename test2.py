from fastapi import FastAPI
app = FastAPI()

@app.get("/multiply")
def multiply(a:int,b:int):
    return a*b
print(multiply(3,4))


#ngrock http 8000  for exposing local server to public
#uvicorn api_learning.test2:app --reload  for running the server
from pydantic import BaseModel
class divmodel(BaseModel):
    a:int
    b:int
def divide(a:int,b:int):
    return a/b

@app.post("/divide")
def divide_number(model:divmodel):
    return divide(model.a, model.b)