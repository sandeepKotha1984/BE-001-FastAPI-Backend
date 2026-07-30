from sqlalchemy import Column, Integer, String


class Employee(Base):
    __tablename__ = "employees"

    emp_no = Column(Integer, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)