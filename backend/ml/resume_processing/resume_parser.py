"""PDF resume text extraction using PyMuPDF.

This module extracts selectable PDF text only; scanned-image OCR is not included.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Union

import pymupdf as fitz


def clean_resume_text(text: str) -> str:
    """Apply the same minimal, non-destructive cleanup used in Kaggle Notebook 01."""
    text = (text or "").replace("\x00", " ")
    text = re.sub(r"\r\n?", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> str:
    """Extract and clean selectable text from every page of PDF bytes."""
    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")

    try:
        with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
            page_texts = [page.get_text("text") for page in document]
    except (fitz.FileDataError, RuntimeError) as exc:
        raise ValueError("The uploaded file is not a readable PDF.") from exc

    text = clean_resume_text("\n".join(page_texts))
    if not text:
        raise ValueError(
            "No selectable text was found. The PDF may be scanned or image-only; OCR is not enabled."
        )
    return text


def extract_text_from_pdf(pdf_path: Union[str, Path]) -> str:
    """Read a PDF from disk and extract its selectable text."""
    path = Path(pdf_path)
    if not path.is_file():
        raise FileNotFoundError(f"Resume PDF not found: {path}")
    return extract_text_from_pdf_bytes(path.read_bytes())
