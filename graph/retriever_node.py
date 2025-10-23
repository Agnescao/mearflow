from graph.graph_state import AgentState
from rag_agent import retriever


def retrieve_node(state:AgentState):
    """retrieve node"""
    logging.info("retrieve_node")
    question = (state['question'])
    documents = retriever.invoke( question)