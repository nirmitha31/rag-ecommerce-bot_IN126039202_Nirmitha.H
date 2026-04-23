from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vectorstore(chunks):
    return Chroma.from_documents(chunks, embedding_model)

def get_retriever(vectorstore):
    return vectorstore.as_retriever(search_kwargs={"k": 3})