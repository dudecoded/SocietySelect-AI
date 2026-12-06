"""Exact skill-to-society matching baseline from Kaggle Notebook 05."""
from __future__ import annotations
from typing import Mapping, Sequence
from .normalization import canonicalize_skill, parse_skill_list

SOCIETY_REQUIREMENTS: dict[str, list[str]] = {
    "AI & Data Science Society": ["python", "numpy", "pandas", "scikit-learn", "machine learning", "sql", "data visualization"],
    "Web Development Society": ["html", "css", "javascript", "react", "node.js", "rest api", "git"],
    "Cybersecurity Society": ["linux", "computer networks", "python", "wireshark", "cybersecurity", "bash", "owasp top 10"],
    "UI/UX & Design Society": ["figma", "canva", "ui/ux", "wireframing", "prototyping", "graphic design", "typography"],
    "Competitive Programming Society": ["c++", "java", "data structures", "algorithms", "problem solving", "python"],
}

def match_skills(student_skills: Sequence[str] | str, requirements: Sequence[str]) -> dict:
    """Return transparent exact-overlap counts, percentages, and missing skills."""
    skills = set(parse_skill_list(student_skills))
    required = [canonicalize_skill(item) for item in requirements]
    matched = [item for item in required if item in skills]
    missing = [item for item in required if item not in skills]
    total = len(required)
    return {
        "matched_required_skills": matched,
        "matched_student_skills": matched.copy(),
        "missing_required_skills": missing,
        "exact_match_count": len(matched),
        "semantic_match_count": 0,
        "total_matched_count": len(matched),
        "required_skill_count": total,
        "match_percentage": round(len(matched) / total * 100.0, 2) if total else 0.0,
        "match_type": "exact",
    }

def match_student_to_societies(student_skills: Sequence[str] | str,
                               society_requirements: Mapping[str, Sequence[str]] | None = None) -> list[dict]:
    requirements_map = society_requirements or SOCIETY_REQUIREMENTS
    return [{"society": society, **match_skills(student_skills, requirements)}
            for society, requirements in requirements_map.items()]
