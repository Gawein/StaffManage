from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    department = Column(String, nullable=False)
    role = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hire_date = Column(Date, nullable=False)
    staff_skills = relationship("StaffSkill", back_populates="staff", cascade="all, delete")


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    category = Column(String, nullable=False)
    staff_skills = relationship("StaffSkill", back_populates="skill", cascade="all, delete")


class StaffSkill(Base):
    __tablename__ = "staff_skills"

    id = Column(Integer, primary_key=True, index=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    level = Column(String, nullable=False)  # 初級 / 中級 / 上級
    staff = relationship("Staff", back_populates="staff_skills")
    skill = relationship("Skill", back_populates="staff_skills")
