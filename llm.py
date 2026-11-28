
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings

# Chat Model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.3
)

# Embedding Model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)
