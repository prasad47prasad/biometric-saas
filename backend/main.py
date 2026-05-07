from fastapi import FastAPI
from database import engine, SessionLocal
import models

app = FastAPI()

# Create MySQL tables
models.Base.metadata.create_all(bind=engine)


@app.post("/api/company")
def create_company(data: dict):
    db = SessionLocal()

    company = models.Company(
        company_name=data.get("company_name"),
        company_code=data.get("company_code")
    )

    db.add(company)
    db.commit()
    db.close()

    return {"message": "Company created"}


@app.post("/api/device")
def create_device(data: dict):
    db = SessionLocal()

    device = models.Device(
        company_code=data.get("company_code"),
        device_name=data.get("device_name"),
        device_ip=data.get("device_ip"),
        device_port=data.get("device_port"),
        location=data.get("location")
    )

    db.add(device)
    db.commit()
    db.close()

    return {"message": "Device added"}


@app.post("/api/attendance")
def receive_attendance(data: dict):
    db = SessionLocal()

    existing = db.query(models.Attendance).filter(
        models.Attendance.employee_id == data.get("employee_id"),
        models.Attendance.timestamp == data.get("timestamp")
    ).first()

    if existing:
        db.close()
        return {"message": "Duplicate skipped"}

    record = models.Attendance(
        company_code=data.get("company_code"),
        device_ip=data.get("device_ip"),
        employee_id=data.get("employee_id"),
        timestamp=data.get("timestamp"),
        status=data.get("status"),
    )

    db.add(record)
    db.commit()
    db.close()

    return {"message": "Attendance stored"}


@app.get("/api/attendance")
def get_attendance():
    db = SessionLocal()
    records = db.query(models.Attendance).all()

    result = []
    for r in records:
        result.append({
            "id": r.id,
            "company_code": r.company_code,
            "device_ip": r.device_ip,
            "employee_id": r.employee_id,
            "timestamp": r.timestamp,
            "status": "Check-In" if r.status == "0" else "Check-Out"
        })

    db.close()
    return result

@app.post("/api/employee")
def create_employee(data: dict):
    db = SessionLocal()

    employee = models.Employee(
        company_code=data.get("company_code"),
        employee_id=data.get("employee_id"),
        employee_name=data.get("employee_name"),
        department=data.get("department"),
        designation=data.get("designation")
    )

    db.add(employee)
    db.commit()
    db.close()

    return {"message": "Employee created"}

@app.get("/api/attendance/details")
def get_attendance_details():
    db = SessionLocal()

    records = db.query(models.Attendance).all()

    result = []

    for r in records:
        employee = db.query(models.Employee).filter(
            models.Employee.company_code == r.company_code,
            models.Employee.employee_id == r.employee_id
        ).first()

        result.append({
            "id": r.id,
            "company_code": r.company_code,
            "device_ip": r.device_ip,
            "employee_id": r.employee_id,
            "employee_name": employee.employee_name if employee else "Unknown",
            "department": employee.department if employee else "Unknown",
            "designation": employee.designation if employee else "Unknown",
            "timestamp": r.timestamp,
            "status": "Check-In" if r.status == "0" else "Check-Out"
        })

    db.close()
    return result