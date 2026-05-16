from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import date

from app.database import get_db
from app.models import Staff

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def staff_list(request: Request, db: Session = Depends(get_db)):
    staff = db.query(Staff).all()
    return templates.TemplateResponse("list.html", {"request": request, "staff": staff})


@router.get("/staff/new")
def new_staff_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request, "staff": None})


@router.post("/staff/new")
def create_staff(
    name: str = Form(...),
    department: str = Form(...),
    role: str = Form(...),
    email: str = Form(...),
    hire_date: date = Form(...),
    db: Session = Depends(get_db),
):
    staff = Staff(name=name, department=department, role=role, email=email, hire_date=hire_date)
    db.add(staff)
    db.commit()
    return RedirectResponse("/", status_code=303)


@router.get("/staff/{staff_id}/edit")
def edit_staff_form(staff_id: int, request: Request, db: Session = Depends(get_db)):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()
    return templates.TemplateResponse("form.html", {"request": request, "staff": staff})


@router.post("/staff/{staff_id}/edit")
def update_staff(
    staff_id: int,
    name: str = Form(...),
    department: str = Form(...),
    role: str = Form(...),
    email: str = Form(...),
    hire_date: date = Form(...),
    db: Session = Depends(get_db),
):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()
    staff.name = name
    staff.department = department
    staff.role = role
    staff.email = email
    staff.hire_date = hire_date
    db.commit()
    return RedirectResponse("/", status_code=303)


@router.post("/staff/{staff_id}/delete")
def delete_staff(staff_id: int, db: Session = Depends(get_db)):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()
    db.delete(staff)
    db.commit()
    return RedirectResponse("/", status_code=303)
