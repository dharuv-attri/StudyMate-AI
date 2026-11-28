
from rag import ask_document
from llm import llm
from system_prompts import SYSTEM_PROMPT


def study_material_tool(vector_store, question):

    context = ask_document(vector_store, question)

    prompt = f"""
    {SYSTEM_PROMPT}

    You are StudyMate AI.

    Answer the student's question using ONLY the
    information provided in the document context.

    DOCUMENT CONTEXT:
    {context}

    STUDENT QUESTION:
    {question}

    Instructions:
    1. Explain in simple English.
    2. Give step-by-step answers.
    3. Use examples when possible.
    4. If the answer is not in the document,
       clearly say that it is not mentioned.
    """

    response = llm.invoke(prompt)

    return response.content
