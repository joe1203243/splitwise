from fastapi import APIRouter 
from pydantic import BaseModel
from database import Groups ,Users ,Expenses
from logic import Expense , validate_expense , ExpenseCreate

router =APIRouter()




@router.post("/expenses") 
def add_expenese(expense : ExpenseCreate ) :
    new_expense = validate_expense(expense)
    Expenses.append(new_expense)
    

