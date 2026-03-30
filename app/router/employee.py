from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.crud import employee_service
from app.schemas import EmployeeCreate, EmployeeUpdate, EmployeeDelete
from app.models import Employee

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("/", response_model=List[EmployeeCreate])
def read_all_employees(db: Session = Depends(get_db)):
    return employee_service.get_all(db)

@router.put("/updateitem/{emp_id}", response_model=EmployeeUpdate) # Removed the brackets []
def update_emp(emp_id: int, emp_in: EmployeeUpdate, db: Session = Depends(get_db)):
    db_emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not db_emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee_service.update(db, db_obj=db_emp, obj_in=emp_in)

@router.patch("/soft-delete/{emp_id}") 
def soft_delete_employee(emp_id: int, db: Session = Depends(get_db)):
    db_emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not db_emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    employee_service.soft_delete(db, db_obj=db_emp)
    return {"message": f"Employee with ID {emp_id} deactivated successfully"}





































