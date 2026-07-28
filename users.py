from pydantic import BaseModel , Field
from fastapi import APIRouter
from database import Users 
from logic import check_email , new_id , User , UserCreate




router = APIRouter()



@router.get("/users")
def users():
    users= Users
    return {'users': users}
# Adding a new user to the data base
@router.post("/users")
def add_user(user : UserCreate) :
    check_email(user.email)
    new_user = User(id = new_id(Users) , name = user.name , email = user.email , debt = 0)
    Users.append(new_user)
    return {"message": "User created", "user": new_user}
