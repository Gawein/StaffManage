from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Skill, Staff, StaffSkill

router = APIRouter(prefix="/skills")
templates = Jinja2Templates(directory="app/templates")

LEVELS = ["初級", "中級", "上級"]


@router.get("")
def skill_list(request: Request, db: Session = Depends(get_db)):
    skills = db.query(Skill).all()
    return templates.TemplateResponse(request, "skills/list.html", {"skills": skills})


@router.get("/new")
def new_skill_form(request: Request):
    return templates.TemplateResponse(request, "skills/form.html", {"skill": None})


@router.post("/new")
def create_skill(
    name: str = Form(...),
    category: str = Form(...),
    db: Session = Depends(get_db),
):
    db.add(Skill(name=name, category=category))
    db.commit()
    return RedirectResponse("/skills", status_code=303)


@router.post("/{skill_id}/delete")
def delete_skill(skill_id: int, db: Session = Depends(get_db)):
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    db.delete(skill)
    db.commit()
    return RedirectResponse("/skills", status_code=303)


@router.get("/assign/{staff_id}")
def assign_skill_form(staff_id: int, request: Request, db: Session = Depends(get_db)):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()
    skills = db.query(Skill).all()
    assigned_ids = {ss.skill_id for ss in staff.staff_skills}
    return templates.TemplateResponse(request, "skills/assign.html", {
        "staff": staff,
        "skills": skills,
        "assigned_ids": assigned_ids,
        "levels": LEVELS,
    })


@router.post("/assign/{staff_id}")
def assign_skill(
    staff_id: int,
    skill_id: int = Form(...),
    level: str = Form(...),
    db: Session = Depends(get_db),
):
    existing = db.query(StaffSkill).filter(
        StaffSkill.staff_id == staff_id,
        StaffSkill.skill_id == skill_id,
    ).first()
    if existing:
        existing.level = level
    else:
        db.add(StaffSkill(staff_id=staff_id, skill_id=skill_id, level=level))
    db.commit()
    return RedirectResponse(f"/skills/assign/{staff_id}", status_code=303)


@router.post("/unassign/{staff_skill_id}")
def unassign_skill(staff_skill_id: int, staff_id: int = Form(...), db: Session = Depends(get_db)):
    ss = db.query(StaffSkill).filter(StaffSkill.id == staff_skill_id).first()
    db.delete(ss)
    db.commit()
    return RedirectResponse(f"/skills/assign/{staff_id}", status_code=303)
