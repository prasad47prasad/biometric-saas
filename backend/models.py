from sqlalchemy import Column, Integer, String
from database import Base


# =====================================
# COMPANY TABLE
# =====================================
class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)

    company_name = Column(String(100))

    company_code = Column(String(50), unique=True)


# =====================================
# DEVICE TABLE
# =====================================
class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)

    company_code = Column(String(50))

    device_name = Column(String(100))

    device_ip = Column(String(50))

    device_port = Column(String(10))

    location = Column(String(100))


# =====================================
# EMPLOYEE TABLE
# =====================================
class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    company_code = Column(String)
    employee_id = Column(String)
    employee_name = Column(String)
    department = Column(String)
    designation = Column(String)


# =====================================
# ATTENDANCE TABLE
# =====================================
class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)

    company_code = Column(String(50))

    device_ip = Column(String(50))

    employee_id = Column(String(50))

    timestamp = Column(String(100))

    status = Column(String(20))
