from pydantic import BaseModel

class PayrollCreate(BaseModel):
    employee_id : int
    month:int
    year:int

class PayrollResponse(BaseModel):
    id:int
    employee_id:int
    month:int
    year:int
    base_salary:int
    days_present:int
    total_days:int
    final_salary:int

    class Config():
        from_attributes = True

        