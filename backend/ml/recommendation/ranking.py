"""Deterministic candidate ranking using skill-match evidence only."""
from __future__ import annotations
from typing import Mapping, Sequence
from ..skill_matching.matching import match_skills
from ..skill_matching.normalization import parse_skill_list

def rank_candidates(candidates: Sequence[Mapping], society_requirements: Mapping[str, Sequence[str]],
                    top_k: int | None = None) -> dict[str, list[dict]]:
    """Rank candidates per society; no exam/interview/project scores are fabricated."""
    ranked_by_society = {}
    for society, requirements in society_requirements.items():
        rows = []
        for candidate in candidates:
            student_id = str(candidate.get("student_id", "")).strip()
            if not student_id:
                continue
            match = match_skills(parse_skill_list(candidate.get("skills", [])), requirements)
            rows.append({
                "student_id": student_id,
                "match_percentage": match["match_percentage"],
                "exact_match_count": match["exact_match_count"],
                "matched_required_skills": match["matched_required_skills"],
                "missing_required_skills": match["missing_required_skills"],
                "recommendation_basis": "exact canonical skill overlap; decision support only",
            })
        rows.sort(key=lambda row: (-row["match_percentage"], -row["exact_match_count"], row["student_id"]))
        for rank, row in enumerate(rows, start=1):
            row["rank_within_society"] = rank
        ranked_by_society[society] = rows[:top_k] if top_k is not None else rows
    return ranked_by_society
