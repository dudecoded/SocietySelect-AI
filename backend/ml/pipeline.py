"""End-to-end resume-to-society recommendation pipeline."""
from __future__ import annotations
from typing import Mapping, Sequence
from .resume_processing.resume_parser import extract_text_from_pdf_bytes
from .skill_matching.skill_extraction import extract_skills
from .skill_matching.matching import SOCIETY_REQUIREMENTS, match_student_to_societies

def process_resume(pdf_bytes: bytes, student_id: str,
                   society_requirements: Mapping[str, Sequence[str]] | None = None) -> dict:
    """Extract PDF text, detect skills, and calculate society match scores."""
    if not student_id or not student_id.strip():
        raise ValueError("student_id is required.")
    text = extract_text_from_pdf_bytes(pdf_bytes)
    skills = extract_skills(text)
    requirements = society_requirements or SOCIETY_REQUIREMENTS
    matches = match_student_to_societies(skills, requirements)
    return {
        "student_id": student_id.strip(),
        "character_count": len(text),
        "extracted_skills": skills,
        "skill_count": len(skills),
        "extraction_method": "dictionary_phrase_matching",
        "society_matches": sorted(matches, key=lambda row: (-row["match_percentage"], row["society"])),
        "decision_note": "Development-stage decision support only. Final recruitment decisions remain with human mentors.",
    }
