import logging

from app.rag.services.retrieval_service import RetrievalService
from app.rag.services.prompt_builder import PromptBuilder


logger = logging.getLogger(__name__)


class RAGService:

    def __init__(
        self,
        retrieval_service,
        llm_client,
        conversation_repository
    ):

        self.retrieval_service = retrieval_service
        self.llm_client = llm_client
        self.conversation_repository = conversation_repository

        self.prompt_builder = PromptBuilder()


    def chat(
        self,
        question: str,
        conversation_id=None,
        document_ids=None
    ):

        # 1. Create a new conversation if needed
        if not conversation_id:

            conversation = (
                self.conversation_repository.create_conversation()
            )

            conversation_id = conversation.id

        else:

            conversation = (
                self.conversation_repository.get_conversation(
                    conversation_id
                )
            )

            if not conversation:
                raise ValueError("Conversation not found")

        # 2. Retrieve previous messages
        history = self.conversation_repository.get_history(
            conversation_id
        )

        # 3. Build history context
        history_text = "\n".join(
            f"{message.role}: {message.content}"
            for message in history
        )

        # 4. Rewrite follow-up question into a standalone question
        if history:

            rewrite_prompt = f"""
    Given the conversation history and latest question,
    rewrite the latest question so it can be understood
    independently.

    Do not answer the question.
    Return only the rewritten question.

    Conversation:
    {history_text}

    Latest question:
    {question}
    """

            try:
                search_question = self.llm_client.generate(
                    rewrite_prompt
                ).strip()
            except Exception as error:
                logger.warning(
                    "Question rewrite failed; using original question: %s",
                    error
                )
                search_question = question

            if not search_question:
                logger.warning(
                    "Question rewrite returned empty text; using original question"
                )
                search_question = question

        else:

            search_question = question

        # 5. Retrieve relevant document chunks
        chunks = self.retrieval_service.retrieve(
            question=search_question,
            top_k=3,
            document_ids=document_ids
        )

        logger.info(
            "RAG retrieved %s document chunks",
            len(chunks)
        )

        # 6. Check retrieval results
        if not chunks:

            answer = (
                "I couldn't find sufficient information "
                "in the uploaded documents."
            )

            sources = []

        else:

            # 7. Build augmented prompt
            prompt = self.prompt_builder.build(
                question,
                chunks
            )

            logger.info(
                "RAG answer prompt length=%s characters",
                len(prompt)
            )

            # 8. Generate answer
            answer = self.llm_client.generate(prompt)

            answer = answer.strip() if isinstance(answer, str) else ""

            if not answer:
                logger.warning("RAG generation returned an empty answer")
                raise RuntimeError(
                    "The language model returned an empty answer"
                )

            sources = [
                {
                    "document_id": chunk["document_id"],
                    "document_name": chunk["document_name"],
                    "chunk_id": chunk["chunk_id"],
                    "page_number": chunk["page_number"],
                    "score": chunk["score"],
                    "excerpt": chunk["content"][:300]
                }
                for chunk in chunks
            ]

        # 9. Save user message
        self.conversation_repository.save_message(
            conversation_id,
            "user",
            question
        )

        # 10. Save AI response
        self.conversation_repository.save_message(
            conversation_id,
            "assistant",
            answer,
            sources
        )

        return {
            "conversation_id": conversation_id,
            "answer": answer,
            "sources": sources
        }