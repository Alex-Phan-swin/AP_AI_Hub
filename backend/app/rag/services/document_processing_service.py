from pathlib import Path

import fitz
from docx import Document as DocxDocument


class DocumentProcessingService:

    def extract_text(self, file_path: str) -> list[dict]:

        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._extract_pdf(path)

        elif extension == ".docx":
            return self._extract_docx(path)

        elif extension == ".txt":
            return self._extract_txt(path)

        raise ValueError("Unsupported document format")


    def _extract_pdf(self, path: Path) -> list[dict]:

        pages = []

        with fitz.open(path) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text("text").strip()

                if text:
                    pages.append({
                        "page_number": page_number,
                        "text": text
                    })

        return pages


    def _extract_docx(self, path: Path) -> list[dict]:

        document = DocxDocument(path)

        paragraphs = [
            paragraph.text.strip()
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        text = "\n".join(paragraphs)

        return [{
            "page_number": None,
            "text": text
        }]


    def _extract_txt(self, path: Path) -> list[dict]:

        text = path.read_text(
            encoding="utf-8",
            errors="replace"
        ).strip()

        return [{
            "page_number": None,
            "text": text
        }]