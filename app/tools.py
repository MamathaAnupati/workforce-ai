import pandas as pd

def calculate_working_hours(employee_id:int):
  df=pd.read_csv("data/timesheets.csv")

  employee=df[df['employee_id']==employee_id]
  if employee.empty:
    return None
  total_hours=int(employee['hours_worked'].sum())
  regular_hours=min(total_hours,40)
  overtime_hours=max(0,total_hours-40)
  return {
    "employee_id":employee_id,
    "total_hours":total_hours,
    "regular_hours":regular_hours,
    "overtime_hours":overtime_hours
  }

