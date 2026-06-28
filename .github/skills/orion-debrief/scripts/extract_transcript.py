#!/usr/bin/env python3
"""
extract_transcript.py — Orion's transcript extractor.
Pulls plain text from a PDF or DOCX file and prints it to stdout.

Usage:
    python extract_transcript.py <path-to-file>

Supported:
    .pdf  — via PyMuPDF (fitz)
    .docx — via python-docx
"""

import sys
from pathlib import Path


def extract_pdf(path: Path) -> str:
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit("ERROR: PyMuPDF not installed. Run: pip install pymupdf")

    doc = fitz.open(str(path))
    pages = []
    for page in doc:
        pages.append(page.get_text())
    doc.close()
    return "\n".join(pages)


def extract_docx(path: Path) -> str:
    try:
        from docx import Document
    except ImportError:
        sys.exit("ERROR: python-docx not installed. Run: pip install python-docx")

    doc = Document(str(path))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


def main():
    if len(sys.argv) != 2:
        print("Usage: python extract_transcript.py <path-to-file>", file=sys.stderr)
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    suffix = path.suffix.lower()

    if suffix == ".pdf":
        text = extract_pdf(path)
    elif suffix in (".docx", ".doc"):
        if suffix == ".doc":
            print(
                "WARNING: Legacy .doc format has limited support. Convert to .docx for best results.",
                file=sys.stderr,
            )
        text = extract_docx(path)
    else:
        print(
            f"ERROR: Unsupported file type '{suffix}'. Supported: .pdf, .docx",
            file=sys.stderr,
        )
        sys.exit(1)

    if not text.strip():
        print("WARNING: Extracted text is empty — file may be image-based or encrypted.", file=sys.stderr)

    print(text)


if __name__ == "__main__":
    main()
