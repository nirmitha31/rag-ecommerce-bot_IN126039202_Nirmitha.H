from langgraph.graph import StateGraph
from src.intent import detect_intent

def build_graph(retriever, generator):

    def process(state):
        query = state["query"]
        intent = detect_intent(query)

        if intent == "ESCALATE":
            return {"response": "Escalated to human support."}

        docs = retriever.invoke(query)

        if not docs:
            return {"response": "No relevant info found. Escalating to human."}

        answer = generator(query, docs)

        return {"response": answer}

    graph = StateGraph(dict)
    graph.add_node("process", process)
    graph.set_entry_point("process")

    return graph.compile()