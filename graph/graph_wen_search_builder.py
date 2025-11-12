import logging
import uuid

from dotenv.variables import Literal
from langchain_core.prompts import PromptTemplate
from langgraph.checkpoint.memory import MemorySaver
from langgraph.constants import START, END
from langgraph.graph import StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from graph.generate_node import generate_node
from graph.graph_state import AgentState, grade
from graph.agent_node import agent
from graph.rewrite import rewrite
from llms.llms import llm
from rag_agent import retriever_tool


def grade_doc(state: AgentState) -> Literal["generate_node", "retrieve"]:
    """动态路由决定是否可以进入genreate node or retrieve"""
    # 评分逻辑, 使用模型进行评分
    logging.info("elevuate the relevance between answer and docs")
    docs = state['messages'][-1]['content']
    question = state['messages'][0]['content']
    # json schema for response format evaluation with grade model
    # "grade": {binary_score: "yes" or "no"}
    llm_with_structured = llm.with_structured_output(grade)

    # prompt for evaluation
    prompt = PromptTemplate(
        input_variables=["question", "docs"],
        teamplate="""
        You are an evaluation on relevance of searched documents and user input .
        You are given a question and searched documents.
        You need to evaluate the relevance between the answer and the documents.
        You need to return a json object with the key "grade" and the value is a binary score "yes" or "no".
        Question: {question}
        Documents: {docs}
        Grade:
        """,
    )
    chain_of_thought = prompt | llm_with_structured
    response = chain_of_thought.invoke({"question": question, "docs": docs})
    if response['grade']['binary_score'] == "yes":
        return "generate_node"
    else:
        return "retrieve"

def decision_node(state: AgentState) -> Literal["generate_node", "transform"]:
    """动态路由决定是否可以进入genreate node or retrieve"""
    # 评分逻辑, 使用模型进行评分
    logging.info("elevuate the relevance between answer and docs")
    docs = state['messages'][-1]['content']
    question = state['messages'][0]['content']
    # json schema for response format evaluation with grade model
    # "grade": {binary_score: "yes" or "no"}
    llm_with_structured = llm.with_structured_output


# generate 的结果需要从多角度进行评价， 1.结果的相关度度 2.是否有幻觉
# setup  workflow
workflow = StateGraph(AgentState)
workflow.add_node(
    "agent",
    agent
)
workflow.add_node(
    "retrieve",
    ToolNode([retriever_tool])
)
workflow.add_node('rewrite', rewrite)
workflow.add_node(
    "generate",
    generate_node
)

# add edges
workflow.add_edge(START, "agent")
workflow.add_conditional_edges("agent", tools_condition, {'tools': 'retrieve', END: END})

# reflection edge
workflow.add_conditional_edges("retrieve", grade_doc)

workflow.add_edge("rewrite", "agent")
workflow.add_edge("agent", END)

# 文档评价逻辑

memory = MemorySaver()
graph = workflow.compile(checkpoint=memory)

# draw_graph(graph,'graph_rag.png')

while True:
    question = input("请输入问题：")
    if question == "exit":
        break
    response = graph.stream({"input": question},config={"tread_id": str(uuid)})
    print(response)
