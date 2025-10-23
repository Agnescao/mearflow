import logging

from langchain_core.messages import HumanMessage

from graph.graph_state import AgentState
from graph.human_message import get_last_human_message
from llms.llms import llm


def rewrite(state:AgentState):
    logging.info("rewrite_node")
    message = state['messages']
    question = get_last_human_message(message)# 获取用户输入
    msg = [
        HumanMessage(
            content=f"请你将下面的问题，进行润色，变得更专业，更正式 这是初始问题：{question} 请只返回润色后的问题，不要其他多余的内容",

        )
    ]

    # 评分模型

    response = llm.invoke(msg) # 调用模型生成更好的 问题
    return {'messages': [response]}