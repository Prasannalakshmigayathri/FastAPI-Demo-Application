from fastapi import FastAPI
from app.database import engine, Base
from app.router import employee

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management API")

app.include_router(employee.router)

























# from fastapi import FastAPI, Depends
# from sqlalchemy.orm import Session
# from app.database import engine, Base, get_db
# from app.models import Employee
# from app.router import employee

# Base.metadata.create_all(bind=engine)

# app = FastAPI(title="Employee Management API")

# @app.get("/additem")
# def add_item(db: Session = Depends(get_db)):
#     new_employee = Employee(
#         name="Prasanna", 
#         age=20, 
#         city="Chennai"
#     )
#     # print(new_employee)
#     db.add(new_employee)
#     db.commit()
#     db.refresh(new_employee)
#     return {"message": "Employee added", "data": new_employee}

# @app.get("/getitem")
# def get_employees(db: Session = Depends(get_db)):
#     employees = db.query(Employee).all()  #first() -> returns only first row, last() -> returns the last row
#     # employees = Employee.objects.all()
#     return {"message": "All employees retrieved", "data": employees}

# @app.put("/updateitem/{emp_id}") #parameter passed in the update in the docs
# def update_employee(emp_id: int, db: Session = Depends(get_db)):
#     employee = db.query(Employee).filter(Employee.id == emp_id).first() #Employee(id) -> already exists in the db(base model), emp_id -> user input
#     # print(update_employee)
#     employee.name = "Sanna"
#     employee.age = 21
#     db.commit()
#     db.refresh(employee)
#     return {"message": "Employee updated", "data": employee}

# @app.delete("/deleteitem/{emp_id}")
# def delete_employee(emp_id: int, db: Session = Depends(get_db)):
#     employee = db.query(Employee).filter(Employee.id == emp_id).first()
#     # if employee.is_active == False:
#     #     return True
#     db.delete(employee)
#     db.commit()
#     return {"message": f"Employee with ID {emp_id} deleted successfully"}


# app.include_router(employee.router)




