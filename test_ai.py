from langchain_ollama import ChatOllama

print("===== STUDYMATE AI TEST =====")

try:
    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0.7
    )

    response = llm.invoke(
        "Introduce yourself as StudyMate AI and explain how you help students."
    )

    print(response.content)
    print("\nSUCCESS: AI is working!")

except Exception as e:
    print("ERROR:", e)