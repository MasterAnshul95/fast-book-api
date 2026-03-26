from pydantic import BaseModel
from datetime import date,datetime

class AttendanceCreate(BaseModel):
    id:int
    
class AttendanceResponse(BaseModel):
    id:int
    employee_id:int
    date:date
    check_in:datetime
    check_out:datetime|None

    class Config():
        from_attributes = True