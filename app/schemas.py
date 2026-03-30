from pydantic import BaseModel, ConfigDict
from typing import Optional

class EmployeeBase(BaseModel):
    name: str
    age: int
    city: Optional[str] = "Chennai"
    model_config = ConfigDict(from_attributes=True)

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel): 
    name: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None

class EmployeeResponse(EmployeeBase):
    id: int
    is_active: bool

class EmployeeDelete(BaseModel):
    id: int
    is_active: bool
