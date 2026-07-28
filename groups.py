from fastapi import APIRouter , HTTPException
from pydantic import BaseModel
from database import Groups , Users ,Expenses
from logic import new_id , group_operations ,Group , GroupCreate , balance_calculator


router =APIRouter()
# - List all groups in db
@router.get("/groups")
def show_groups() :
    groups = Groups 
    return{'Groups' : groups}

# - Adding a new group to the db
@router.post("/groups") 
def add_group (group : GroupCreate) :
    new_group = group_operations(group) 
    Groups.append(new_group) 
    return {"message" : "Group created" , "Group" : new_group}

@router.get("/groups/{group_id}/balance") 
def get_balance (group_id : int) :
    current_group = None
    for group in Groups :
        if group.id == group_id :
            current_group = group 
    print(balance_calculator(current_group))