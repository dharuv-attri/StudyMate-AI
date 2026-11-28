
from llm import llm
from rag import ask_document
from system_prompts import SYSTEM_PROMPT


def ask_study_material(vector_store, question):

    context = ask_document(vector_store, question)

    prompt = f"""
    {SYSTEM_PROMPT}

    DOCUMENT CONTEXT:
    {context}

    STUDENT QUESTION:
    {question}

    Explain the answer in simple language.

    Use only the information available in the document.
    If the answer is missing, clearly mention that.
    """

    response = llm.invoke(prompt)

    return response.content
