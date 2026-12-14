from sqlalchemy.orm import Session

from app.rag.models.document import (
    Document,
    DocumentChunk
)



class DocumentRepository:

    def __init__(self, db: Session):

        self.db = db


    def create_document(self, name: str, file_path: str):

        document = Document(
            name=name,
            file_path=file_path,
            status="processing"
        )

        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)

        return document


    def save_chunks(self, document_id: str, chunks: list[dict]):

        records = []

        for chunk in chunks:

            record = DocumentChunk(
                id = chunk["id"],
                document_id=document_id,
                chunk_index=chunk["chunk_index"],
                content=chunk["text"],
                page_number=chunk["page_number"]
            )

            records.append(record)

        self.db.add_all(records)
        self.db.commit()

        return records


    def update_status(self, document: Document, status: str):

        document.status = status

        self.db.commit()
        self.db.refresh(document)

        return document


    def get_all(self):

        return (
            self.db.query(Document)
            .order_by(Document.created_at.desc())
            .all()
        )

    def get_chunks_by_ids(self, chunk_ids):


        return (
            self.db.query(DocumentChunk)
            .filter(DocumentChunk.id.in_(chunk_ids))
            .all()
        )