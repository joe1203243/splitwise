from fastapi import APIRouter , HTTPException
from pydantic import BaseModel
from database import  Users , Groups , Expenses , Users_balance

## User objects
class User(BaseModel) :
    id : int
    name : str
    email : str


class UserCreate(BaseModel) :
    name : str
    email : str





## Group objects
class Group(BaseModel) :
    id : int
    name : str
    members : list[int] = []
class GroupCreate(BaseModel) :
     name : str 
     members : list[int] = []


# Expense object


class ExpenseCreate(BaseModel) :
    group_id : int
    payer_id : int
    amount : int
    description : str


class Expense(BaseModel) :
    group_id : int
    payer_id : int
    amount : int
    description : str
    participants : list[int] = []




## Routers related functions
def group_operations(group) :
    user_id = []
    for user in Users :
        user_id.append(user.id)
    if not all(item in user_id for item in group.members):
        raise HTTPException(status_code=404 , detail="User not found")
    new_group = Group(
            id=new_id(Groups),
            name=group.name,
            members=group.members
        )
    return new_group

def check_email (user_email) :
    for user in Users : 
        if user.email == user_email :
            raise  HTTPException(status_code=409 , detail="This email already taken , please add a new one")





def validate_expense(expense) :

    if not expense.group_id in [grp.id for grp in Groups] :
        raise HTTPException(status_code=404 , detail="Group does not exist")
    for group in Groups : 
        if group.id == expense.group_id :
            current_parparticipants = group.members
    if not expense.payer_id in current_parparticipants :
        raise HTTPException(status_code=404 , detail="User does not exist")
    if not 1 <= int(expense.amount) : 
        raise HTTPException(status_code="404" , detail ="Invalid amount")
    new_expense = Expense( 
        group_id = expense.group_id ,
        payer_id = expense.payer_id  ,
        amount = expense.amount , 
        description = expense.description  ,
        participants = current_parparticipants
    )
    return new_expense



                                                               
def balance_calculator(group) :
   balances = {
       
   }
   for user in group.members :
       balances.update({user : 0})

   for expense in Expenses :
       if group.id == expense.group_id :
         share  = int(expense.amount)/len(expense.participants)
         for par in expense.participants :
             if par == expense.payer_id :
                 payer_balance = balances[par] + (expense.amount - share)
                 balances.update({par : payer_balance})
             else :
                 others_balance = balances[par] - share
                 balances.update({par : others_balance })
   return balances
        
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 

        

            




    








# General functions
def new_id (current_list) :
    new_id = len(current_list) + 1
    return new_id
    
