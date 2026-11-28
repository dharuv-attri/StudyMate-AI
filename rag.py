
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pypdf import PdfReader

from llm import embeddings


def process_pdf(uploaded_file):

    # 1. Read PDF
    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    if not text.strip():
        raise ValueError("No readable text found in PDF.")

    # 2. Convert text into document
    document = Document(page_content=text)

    # 3. Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_documents([document])

    # 4. Store chunks in ChromaDB
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="studymate_documents"
    )

    return vector_store


def ask_document(vector_store, question):

    # 5. Search relevant information
    results = vector_store.similarity_search(
        question,
        k=3
    )

    context = "\n\n".join(
        document.page_content for document in results
    )

    return context
