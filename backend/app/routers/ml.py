"""FastAPI endpoints for the SocietySelect AI resume and skill pipeline."""
from __future__ import annotations
from typing import Any
from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import BaseModel, Field
from ml.pipeline import process_resume
from ml.skill_matching.matching import SOCIETY_REQUIREMENTS, match_skills
from ml.recommendation.ranking import rank_candidates

router = APIRouter(prefix="/ml", tags=["ML / NLP"])

class SkillMatchRequest(BaseModel):
    student_skills: list[str] = Field(default_factory=list)
    society: str

class CandidateInput(BaseModel):
    student_id: str
    skills: list[str] = Field(default_factory=list)

class RecommendationRequest(BaseModel):
    candidates: list[CandidateInput]
    society: str
    top_k: int | None = Field(default=10, ge=1, le=100)

@router.post("/process-resume")
async def process_resume_endpoint(student_id: str = Form(...), file: UploadFile = File(...)) -> dict[str, Any]:
    """Upload a PDF and return extracted skills and society matches."""
    if file.content_type not in {"application/pdf", "application/octet-stream"}:
        raise HTTPException(status_code=415, detail="Only PDF resumes are supported.")
    payload = await file.read()
    if len(payload) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="PDF exceeds the 10 MB limit.")
    try:
        return process_resume(payload, student_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@router.post("/match-skills")
def match_skills_endpoint(request: SkillMatchRequest) -> dict[str, Any]:
    """Match supplied skills against a configured society."""
    requirements = SOCIETY_REQUIREMENTS.get(request.society)
    if requirements is None:
        raise HTTPException(status_code=404, detail=f"Unknown society. Available: {list(SOCIETY_REQUIREMENTS)}")
    return {"society": request.society, **match_skills(request.student_skills, requirements)}

@router.post("/recommend")
def recommend_endpoint(request: RecommendationRequest) -> dict[str, Any]:
    """Rank candidates by exact skill overlap for one configured society."""
    requirements = SOCIETY_REQUIREMENTS.get(request.society)
    if requirements is None:
        raise HTTPException(status_code=404, detail=f"Unknown society. Available: {list(SOCIETY_REQUIREMENTS)}")
    candidates = [candidate.model_dump() for candidate in request.candidates]
    ranked = rank_candidates(candidates, {request.society: requirements}, request.top_k)
    return {"society": request.society, "recommendations": ranked[request.society]}
