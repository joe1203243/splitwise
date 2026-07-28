from fastapi import FastAPI
from pydantic import BaseModel
from users import router as user_router
from groups import router as group_router
from expense import router as expense_router



app = FastAPI()

# User operations
# - Add user
# - Edit user
# - List all users
# - Get user by ID
app.include_router(user_router)

#Group operations 
# - Add group
# - Edit group
app.include_router(group_router)

#Expense operations 
app.include_router(expense_router)