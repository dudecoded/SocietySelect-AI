"""Transparent dictionary-based skill extraction from Kaggle Notebook 02."""
from __future__ import annotations
import re
from typing import Mapping, Sequence

SKILL_ALIASES: dict[str, list[str]] = {
    "python": ["python", "python programming"], "c": ["c language", "programming in c"],
    "c++": ["c++", "cpp"], "java": ["java"], "javascript": ["javascript", "js"],
    "typescript": ["typescript"], "html": ["html"], "css": ["css"], "react": ["react", "react.js"],
    "node.js": ["node.js", "nodejs"], "express.js": ["express", "express.js"],
    "fastapi": ["fastapi"], "flask": ["flask"], "spring boot": ["spring boot"],
    "sql": ["sql", "structured query language"], "mysql": ["mysql"],
    "postgresql": ["postgresql", "postgres"], "mongodb": ["mongodb", "mongo db"],
    "sqlite": ["sqlite"], "numpy": ["numpy"], "pandas": ["pandas"],
    "scikit-learn": ["scikit-learn", "sklearn"], "machine learning": ["machine learning"],
    "deep learning": ["deep learning"], "tensorflow": ["tensorflow"], "pytorch": ["pytorch"],
    "nlp": ["natural language processing", "nlp"], "nltk": ["nltk"], "spacy": ["spacy"],
    "sentence transformers": ["sentence transformers", "sentence-transformers"],
    "cosine similarity": ["cosine similarity"],
    "data visualization": ["data visualization", "data visualisation"],
    "power bi": ["power bi", "powerbi"], "excel": ["microsoft excel", "excel"],
    "figma": ["figma"], "canva": ["canva"], "ui/ux": ["ui/ux", "ui ux", "user interface", "user experience"],
    "wireframing": ["wireframing", "wireframe"], "prototyping": ["prototyping", "prototype"],
    "graphic design": ["graphic design"], "illustration": ["illustration"], "typography": ["typography"],
    "accessibility": ["accessibility"], "data structures": ["data structures", "data structure", "dsa"],
    "algorithms": ["algorithms", "algorithm"], "problem solving": ["problem solving", "problem-solving"],
    "git": ["git", "github"], "docker": ["docker"], "linux": ["linux"],
    "bash": ["bash", "shell scripting"],
    "computer networks": ["computer networks", "networking", "networks"],
    "wireshark": ["wireshark"],
    "cybersecurity": ["cybersecurity", "cyber security", "information security"],
    "owasp top 10": ["owasp top 10", "owasp"],
    "rest api": ["rest api", "rest apis", "restful api", "restful apis"],
    "opencv": ["opencv", "open cv"], "statistics": ["statistics", "statistical analysis"],
    "communication": ["communication skills", "communication"],
    "teamwork": ["teamwork", "team work"],
}

def _contains_term(text: str, term: str) -> bool:
    pattern = r"(?<![a-z0-9+#])" + re.escape(term.strip().lower()) + r"(?![a-z0-9+#])"
    return re.search(pattern, text.lower()) is not None

def extract_skills(text: str, aliases: Mapping[str, Sequence[str]] | None = None) -> list[str]:
    """Return sorted canonical skills found in resume text."""
    vocabulary = aliases or SKILL_ALIASES
    source_text = text or ""
    found = [canonical for canonical, variants in vocabulary.items()
             if any(_contains_term(source_text, variant) for variant in variants)]
    return sorted(set(found))
