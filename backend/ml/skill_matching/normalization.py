"""Canonical skill-name normalization shared by matching modules."""
from __future__ import annotations
import re

SKILL_NORMALIZATION_ALIASES = {
    "js": "javascript", "javascript (js)": "javascript", "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn", "nodejs": "node.js", "node js": "node.js",
    "ui ux": "ui/ux", "user interface design": "ui/ux", "user experience design": "ui/ux",
    "data structure": "data structures", "algorithm": "algorithms",
    "restful api": "rest api", "rest apis": "rest api",
}

def normalize_text(value: object) -> str:
    return re.sub(r"\s+", " ", str(value).strip().lower())

def canonicalize_skill(skill: object) -> str:
    normalized = normalize_text(skill)
    return SKILL_NORMALIZATION_ALIASES.get(normalized, normalized)

def parse_skill_list(value: object) -> list[str]:
    """Parse a list or comma/semicolon/pipe-separated skills string."""
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        items = value
    else:
        text = str(value).strip()
        if not text:
            return []
        if text.startswith("[") and text.endswith("]"):
            text = text[1:-1]
        items = re.split(r"[,;|]", text)
    return sorted({canonicalize_skill(str(item).strip().strip("'\\""))
                   for item in items if str(item).strip()})
