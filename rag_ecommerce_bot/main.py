from src.ingestion import load_and_split
from src.retrieval import create_vectorstore, get_retriever
from src.llm import generate_answer
from src.graph import build_graph

# Load PDFs
chunks1 = load_and_split("data/refund_policy.pdf")
chunks2 = load_and_split("data/shipping_policy.pdf")

all_chunks = chunks1 + chunks2

# Create vector DB
vectorstore = create_vectorstore(all_chunks)
retriever = get_retriever(vectorstore)

# Build graph
app = build_graph(retriever, generate_answer)

# Run chatbot
while True:
    query = input("You: ")
    result = app.invoke({"query": query})
    print("Bot:", result["response"])