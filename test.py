from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Create(BaseModel):
    id:int
    name:str
    age:int
    img:str


userlar = [
    {"id":1,"name":"SAYDULLOH","age":15,"img":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRZ04c_j5S--aMf85tWs98duCL2T-1XQxn0PO-Pnh-At9oXF6P5zexe06SIQ6zY&s&ec=121507544"}
]


@app.get("/api")
def olish():
    return userlar


@app.post("/api-create")
def create(user:Create):
    userlar.append(user)
    return f"{user.name} ismi qo'shildi"


@app.put("/api-update/{user}")
def update(user:int, updateUser:Create):
    for u in userlar:
        if u["id"] == user:
            u["id"] = updateUser.id
            u["name"] = updateUser.name
            u["age"] = updateUser.age
            u["img"] = updateUser.img
            return f"{user} yangilandi"
