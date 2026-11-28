
# ==========================================
# STUDYMATE AI - STUDENT LEARNING ASSISTANT
# ==========================================

import streamlit as st
from io import BytesIO

from llm import llm
from rag import process_pdf
from shared_tools import study_material_tool


# ==========================================
# 1. WEBSITE SETTINGS
# ==========================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# 2. WEBSITE COLOURS AND DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #f0fdfa;
}

section[data-testid="stSidebar"] {
    background-color: #064e3b;
}

section[data-testid="stSidebar"] * {
    color: white;
}

h1, h2, h3 {
    color: #065f46;
}

.stButton button {
    background-color: #047857;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton button:hover {
    background-color: #0f766e;
    color: white;
}

.stTextInput input {
    border-radius: 10px;
}

.stTextArea textarea {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. AI FUNCTION
# ==========================================

def ask_ai(prompt):

    response = llm.invoke(prompt)

    return response.content


# ==========================================
# 4. SAVE CHAT DATA
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "rag_history" not in st.session_state:
    st.session_state.rag_history = []

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🎓 StudyMate AI")

st.sidebar.write("Your Smart Learning Partner")

st.sidebar.divider()

page = st.sidebar.radio(
    "Choose Your Tool",
    [
        "🏠 Dashboard",
        "💬 AI Study Chat",
        "📄 PDF Summarizer",
        "🧠 Quiz Generator",
        "📖 Explain Any Topic",
        "📚 RAG Document Chat"
    ]
)

st.sidebar.divider()

st.sidebar.success("🟢 Local AI Connected")


# ==========================================
# 6. DASHBOARD
# ==========================================

if page == "🏠 Dashboard":

    st.title("🎓 Welcome to StudyMate AI")

    st.subheader("Your Personal AI Learning Assistant")

    st.info(
        "Learn smarter, understand faster "
        "and prepare better with Artificial Intelligence."
    )

    st.divider()

    st.header("✨ Explore Your Learning Tools")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("💬 AI Study Chat")
        st.write("Ask questions and get easy answers.")

    with col2:
        st.success("📄 PDF Summarizer")
        st.write("Convert long PDFs into simple summaries.")

    with col3:
        st.success("🧠 Quiz Generator")
        st.write("Generate MCQs for exam preparation.")

    col4, col5 = st.columns(2)

    with col4:
        st.success("📖 Explain Any Topic")
        st.write("Understand difficult topics step by step.")

    with col5:
        st.success("📚 RAG Document Chat")
        st.write("Ask questions directly from your PDF.")

    st.divider()

    st.write("👈 Select any tool from the left sidebar.")


# ==========================================
# 7. AI STUDY CHAT
# ==========================================

elif page == "💬 AI Study Chat":

    st.title("💬 AI Study Chat")

    st.write("Ask anything related to your studies.")

    # Show previous messages

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Take question from student

    question = st.chat_input("Ask your question here...")

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("StudyMate is thinking..."):

                answer = ask_ai(
                    f"""
                    You are StudyMate AI.

                    Explain everything in simple English.
                    Use examples and step-by-step explanations.

                    Student Question:
                    {question}
                    """
                )

                st.markdown(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    if st.button("Clear Chat"):

        st.session_state.chat_history = []

        st.rerun()


# ==========================================
# 8. PDF SUMMARIZER
# ==========================================

elif page == "📄 PDF Summarizer":

    st.title("📄 PDF Summarizer")

    st.write("Upload your PDF and generate a summary.")

    uploaded_file = st.file_uploader(
        "Choose your PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.success("PDF uploaded successfully!")

        if st.button("Generate Summary"):

            try:

                with st.spinner("Reading your PDF..."):

                    from pypdf import PdfReader

                    reader = PdfReader(
                        BytesIO(uploaded_file.getvalue())
                    )

                    pdf_text = ""

                    for page_data in reader.pages:

                        pdf_text += page_data.extract_text() or ""

                    if not pdf_text.strip():

                        st.warning(
                            "No readable text found in this PDF."
                        )

                    else:

                        summary = ask_ai(
                            f"""
                            Summarize this study material.

                            Use:
                            1. Simple English
                            2. Important headings
                            3. Key points
                            4. Definitions
                            5. Examples

                            PDF CONTENT:

                            {pdf_text[:8000]}
                            """
                        )

                        st.header("📝 Your PDF Summary")

                        st.markdown(summary)

            except Exception as error:

                st.error(f"PDF Error: {error}")


# ==========================================
# 9. QUIZ GENERATOR
# ==========================================

elif page == "🧠 Quiz Generator":

    st.title("🧠 AI Quiz Generator")

    st.write("Generate practice questions for your exams.")

    topic = st.text_input(
        "Enter your subject or topic",
        placeholder="Example: Python Programming"
    )

    difficulty = st.selectbox(
        "Choose difficulty",
        ["Easy", "Medium", "Hard"]
    )

    if st.button("Generate Quiz"):

        if topic.strip():

            with st.spinner("Creating your quiz..."):

                quiz = ask_ai(
                    f"""
                    Generate 5 MCQ questions about {topic}.

                    Difficulty: {difficulty}

                    Each question must have:
                    A. First option
                    B. Second option
                    C. Third option
                    D. Fourth option

                    Also provide the correct answer
                    and a short explanation.

                    Use simple English.
                    """
                )

                st.header("🎯 Your Quiz")

                st.markdown(quiz)

        else:

            st.warning("Please enter a topic first.")


# ==========================================
# 10. EXPLAIN ANY TOPIC
# ==========================================

elif page == "📖 Explain Any Topic":

    st.title("📖 Explain Any Topic")

    st.write("Learn difficult concepts in easy language.")

    topic = st.text_input(
        "Enter topic name",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Explain Topic"):

        if topic.strip():

            with st.spinner("Preparing explanation..."):

                explanation = ask_ai(
                    f"""
                    Explain {topic} to a beginner student.

                    Follow this structure:

                    1. Introduction
                    2. Definition
                    3. How it works
                    4. Real life example
                    5. Important points
                    6. Conclusion

                    Use very simple English.
                    """
                )

                st.header("📚 Topic Explanation")

                st.markdown(explanation)

        else:

            st.warning("Please enter a topic first.")


# ==========================================
# 11. RAG DOCUMENT CHAT
# ==========================================

elif page == "📚 RAG Document Chat":

    st.title("📚 RAG Document Chat")

    st.write("Upload a PDF and ask questions from it.")

    uploaded_file = st.file_uploader(
        "Upload your study PDF",
        type=["pdf"],
        key="rag_upload"
    )

    if uploaded_file:

        st.success("PDF selected successfully!")

        if st.button("Process PDF"):

            try:

                with st.spinner("Processing your document..."):

                    st.session_state.vector_store = process_pdf(
                        BytesIO(uploaded_file.getvalue())
                    )

                    st.session_state.rag_history = []

                st.success("Your PDF is ready!")

            except Exception as error:

                st.error(f"Processing Error: {error}")

    # Chat only works after PDF processing

    if st.session_state.vector_store is not None:

        st.divider()

        st.subheader("💬 Ask Your PDF")

        for message in st.session_state.rag_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input(
            "Ask a question about your PDF..."
        )

        if question:

            st.session_state.rag_history.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant"):

                with st.spinner("Searching your PDF..."):

                    answer = study_material_tool(
                        st.session_state.vector_store,
                        question
                    )

                    st.markdown(answer)

            st.session_state.rag_history.append({
                "role": "assistant",
                "content": answer
            })

    else:

        st.info("First upload and process a PDF.")


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "🎓 StudyMate AI | Built with Python, "
    "Streamlit, LangChain and Ollama"
)

st.caption("Your learning journey, powered by AI.")
