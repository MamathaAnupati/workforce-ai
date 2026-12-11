from fastapi import FastAPI,HTTPException
from app.tools import calculate_working_hours
import pandas as pd
app=FastAPI(title="WorkForceAI")
@app.get("/")
def home():
  return{"message":"Welcome to WorkForceAI"}

@app.get("/employees")
def get_employees():
  df=pd.read_csv("data/employees.csv")
  return df.to_dict(orient="records")

@app.get("/employees/{employee_id}")
def get_employee(employee_id:int):
  df=pd.read_csv("data/employees.csv")

  employee=df[df["employee_id"]==employee_id]
  if employee.empty:
    raise HTTPException(
      status_code=404,
      detail="Employee not Found"
    )
  return employee.to_dict(orient="records")[0]

@app.get("/timesheets/{employee_id}")
def get_timesheet(employee_id:int):

  result=calculate_working_hours(employee_id)

  if result is None:
    raise HTTPException(
      status_code=404,
      detail="Timesheet not Found"
    )
  return result
  

