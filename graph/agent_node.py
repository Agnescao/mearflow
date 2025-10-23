import logging
from llms.llms import llm


from graph.graph_state import AgentState
from rag_agent import retriever_tool


def agent(state:AgentState):
    logging.info("agent_node")

    message = state['messages']

    model = llm.bind_tool([retriever_tool])
    response = model.invoke(message)

    return {'messages': [response]}


# tool node for agent no need function