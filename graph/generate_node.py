import logging

from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from scipy.special import ai_zeros

from graph.graph_builder import question
from graph.graph_state import AgentState
from graph.human_message import get_last_human_message
from llms.llms import llm
from rag_agent import prompt


def generate_node(state:AgentState):
    """generate final answer"""
    logging.info("generate_node")


    #question = state['messages'][0]['content'] # 获取用户输入
    question = get_last_human_message(state['messages'])

    lastmessage = state['messages'][-1] # 获取最后一条消息 from retrieve_node
    answer = lastmessage['content']

    prompt = PromptTemplate(
        input_variables=["question", "answer"],
        template="""
        You are a helpful assistant.
        You are given a question and an answer.
        You need to generate a final answer based on the question and answer.
        if the answer is not related to the question, you need to say "I don't know".
        Question: {question}
        Answer: {answer}
        Final Answer:
        """,
    )

    # chain of  thought
    rag_chain = prompt | llm | StrOutputParser() #
    response = rag_chain.invoke({"answer": answer, "question": question})
    ai_message = AIMessage(content=response)
    return {'messages': [ai_message]}
