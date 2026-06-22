from pydantic import BaseModel, Field


class SalaryPredictionRequest(BaseModel):
    job_title: str = Field(..., min_length=1)
    experience_years: int = Field(..., ge=0, le=60)
    education_level: str = Field(..., min_length=1)
    skills_count: int = Field(..., ge=0)
    industry: str = Field(..., min_length=1)
    company_size: str = Field(..., min_length=1)
    location: str = Field(..., min_length=1)
    remote_work: str = Field(..., min_length=1)
    certifications: int = Field(..., ge=0)


class SalaryPredictionResponse(BaseModel):
    estimated_salary: float
    currency: str = "BRL"
    model_name: str
    message: str
