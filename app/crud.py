from sqlalchemy.orm import Session
from .models import Employee
from .schemas import EmployeeCreate, EmployeeUpdate, EmployeeDelete

class EmployeeCRUD:
    def get_all(self, db: Session, skip: int = 0, limit: int = 10):
        return db.query(Employee).filter(Employee.is_active == True).offset(skip).limit(limit).all()

    def get_by_id(self, db: Session, emp_id: int):
        return db.query(Employee).filter(Employee.id == emp_id).first()

    def create(self, db: Session, obj_in: EmployeeCreate):
        db_obj = Employee(**obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    # def get(self, db: Session, obj_in: Employee):
    #     db_obj = Employee(**obj_in.model_dump())
    #     db.commit()
    #     db.refresh(db_obj)
    #     return db_obj

    def update(self, db: Session, db_obj: Employee, obj_in: EmployeeUpdate):
        # db_obj = Employee(**obj_in.model_dump())
        # db_obj = db.query(Employee).filter(Employee.name)
        update_data = obj_in.model_dump(exclude_unset=True) #it will ignore/exclude unnecessary data
        for field, value in update_data.items():
            setattr(db_obj, field, value)
            # db_obj.name = name?
            # db_obj.age = age?

        if db_obj.id == 5:
            db_obj.name = 'John'
        
        # print(update_data)
        # db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete_employee(self, db: Session, emp_id: int):
        db_employee = self.get_by_id(db, emp_id)
        if db_employee:
            db.delete(db_employee)
            db.commit()
        return db_employee

    def soft_delete(self, db: Session, db_obj: Employee):
        # Instead of deleting, we just deactivate
        db_obj.is_active = False
        db.commit()
        db.refresh(db_obj)
        return db_obj

    # def soft_delete(self, db: Session, obj_in: EmployeeDelete):
    #     db_obj = Employee(**obj_in.model_dump())
    #     db_obj.name == 'Nirupama'
    #     # if db_obj.is_active == True:
    #     #     return True
    #     # return False
    #     db.delete(db_obj.name)
    #     db.commit()
    #     db.refresh(db_obj)
    #     return db_obj
            
employee_service = EmployeeCRUD()
