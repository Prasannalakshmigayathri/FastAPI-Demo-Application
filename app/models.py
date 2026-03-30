from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)
    city = Column(String, default="Chennai")
    is_active = Column(Boolean, default=True)




# employee -> base table
# id, name, age, city, is_active -> variable inside the base ModuleNotFoundError

#schemas
# get -> 
# list of employees 
# -> i can just see
# -> add employees
# post 
# -> create item/submit data for processing (redirect)
# put
# -> updates the things we want
# delete
# -> delete with filtering

