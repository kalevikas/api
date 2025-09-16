from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

user_db = {
    1:{"name":"Vikas","age":28},
    2:{"name":"Ankita","age":26},
    3:{"name":"Rohit","age":30}
}


class USER(BaseModel):
    name:str
    age:int

@app.post("/update_user/{user_id}")
def update_user(user_id:int,user:USER):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return user_db[user_id]

    else:
        return {"Error":"User not found"}
    
@app.delete("/delete_user/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"Success":"User deleted"}
    else:
        return {"Error":"User not found"}