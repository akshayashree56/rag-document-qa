import streamlit as st
from pathlib import Path
from sentence_transformers import SentenceTransformer, util

st.set_page_config(page_title="RAG Document QA", page_icon="📚")
st.title("📚 Retrieval-Augmented Question Answering")
st.write("Ask questions based on the provided documents.")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def load_documents():
    documents = []
    folder = Path(__file__).resolve().parent

    for file in sorted(folder.glob("*.txt")):
        text = file.read_text(encoding="utf-8")
        words = text.split()

        # Split into overlapping chunks
        for start in range(0, len(words), 80):
            chunk = " ".join(words[start:start + 100])
            if chunk:
                documents.append({
                    "source": file.name,
                    "text": chunk
                })

    return documents

documents = load_documents()

if not documents:
    st.warning("No documents found. Add .txt files to the documents folder.")
    st.stop()

model = load_model()

@st.cache_resource
def create_embeddings(texts):
    return model.encode(texts, convert_to_tensor=True)
