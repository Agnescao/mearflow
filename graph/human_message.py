from typing import List

from langchain_core.messages import BaseMessage, HumanMessage


def get_last_human_message(messages:List[BaseMessage])->HumanMessage:
    """获取最后一条用户输入"""
    for message in reversed(messages):
        if isinstance(message, HumanMessage):
            return message
    raise ValueError("No human message found")