from uuid import uuid4

from app.rag.models.conversation import (
    Conversation,
    ChatMessage
)


class ConversationRepository:

    def __init__(self, db):

        self.db = db


    def create_conversation(self):

        conversation = Conversation(
            id=str(uuid4())
        )

        self.db.add(conversation)
        self.db.commit()
        self.db.refresh(conversation)

        return conversation


    def get_conversation(self, conversation_id):

        return (
            self.db.query(Conversation)
            .filter(Conversation.id == conversation_id)
            .first()
        )


    def save_message(
        self,
        conversation_id,
        role,
        content,
        sources=None
    ):

        message = ChatMessage(
            conversation_id=conversation_id,
            role=role,
            content=content,
            sources=sources
        )

        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)

        return message


    def get_history(self, conversation_id, limit=12):

        messages = (
            self.db.query(ChatMessage)
            .filter(
                ChatMessage.conversation_id == conversation_id
            )
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
            .all()
        )

        return list(reversed(messages))