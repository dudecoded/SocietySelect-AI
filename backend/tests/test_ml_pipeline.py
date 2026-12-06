"""Tests for the deterministic SocietySelect AI ML baseline."""
import fitz
import pytest
from ml.resume_processing.resume_parser import extract_text_from_pdf_bytes
from ml.skill_matching.skill_extraction import extract_skills
from ml.skill_matching.matching import match_skills, SOCIETY_REQUIREMENTS
from ml.recommendation.ranking import rank_candidates

def make_text_pdf(text: str) -> bytes:
    document = fitz.open()
    page = document.new_page()
    if text:
        page.insert_text((72, 72), text)
    payload = document.tobytes()
    document.close()
    return payload

def test_pdf_text_extraction():
    result = extract_text_from_pdf_bytes(make_text_pdf("Python and SQL developer"))
    assert "Python" in result and "SQL" in result

def test_image_only_or_empty_pdf_is_rejected():
    with pytest.raises(ValueError, match="No selectable text"):
        extract_text_from_pdf_bytes(make_text_pdf(""))

def test_skill_extraction_and_java_javascript_boundary():
    skills = extract_skills("Built with JavaScript, Python, and scikit-learn.")
    assert {"javascript", "python", "scikit-learn"}.issubset(skills)
    assert "java" not in skills

def test_exact_skill_matching():
    result = match_skills(["python", "numpy", "pandas"], SOCIETY_REQUIREMENTS["AI & Data Science Society"])
    assert result["exact_match_count"] == 3
    assert result["match_percentage"] == pytest.approx(42.86)

def test_candidate_ranking():
    candidates = [
        {"student_id": "STU002", "skills": ["python", "numpy"]},
        {"student_id": "STU001", "skills": ["python", "numpy", "pandas"]},
    ]
    ranked = rank_candidates(candidates, {"AI": ["python", "numpy", "pandas"]})["AI"]
    assert [row["student_id"] for row in ranked] == ["STU001", "STU002"]
    assert ranked[0]["rank_within_society"] == 1
