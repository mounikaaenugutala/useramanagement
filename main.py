from model import User
from fastapi import FastAPI

#data
users=[
    User(id=1,name="python",age=40,relation=True,gender="male")
]
#instance of fastapi
app=FastAPI()

#routes
@app.get("/")
async def homepage():
    return {"message":"welcome to fastapi"}
@app.get("/users")
async def user_info():
    return users
#create new user
@app.post("/users")
async def create_user(user:User):
    users.append(user)
    return{"message:"f"new user created sucessfully {user}"}

#http://127.0.0.1:8000/users/5
@app.get("/users/{id}")
async def specified_user(id:int):
    for user in users:
         if user.id==id:
             return user
    return {"error":f"user doesn't found with {id}"}

@app.put("/users/{id}")
async def update_user(id:int,user:User):
    for i in range(len(users)):
        if users[i].id==id:
            users[i]==user
            return {"message":f"user data is updated {user}"}
    return {"error":"failed to update"}
@app.delete("/users/{id}")
async def delete_user(id:int,user:User):
    for i in range(len(users)):
        if users[i].id == id:
            deleted_user = users.pop(i)
            return{"message":f"user data is deleted {user}"}
    return {"error":"failed to delete"}
