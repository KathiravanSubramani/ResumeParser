from pydantic import BaseModel, EmailStr
from typing import List, Optional


class ContactInfo(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    phone: Optional[str]
    location: Optional[str]


class WorkExperience(BaseModel):
    company: Optional[str]
    role: Optional[str]
    duration: Optional[str]
    responsibilities: Optional[List[str]]


class Education(BaseModel):
    degree: Optional[str]
    institution: Optional[str]
    year: Optional[str]


class ResumeData(BaseModel):
    contact: Optional[ContactInfo]
    summary: Optional[str]
    work_experience: Optional[List[WorkExperience]]
    education: Optional[List[Education]]
    skills: Optional[List[str]]
    certifications: Optional[List[str]]


class UploadResponse(BaseModel):
    document_id: str
    extracted_data: ResumeData