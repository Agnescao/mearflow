from dataclasses import Field
from typing import TypedDict, Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages
from pydantic import BaseModel


class AgentState(TypedDict):
    #
    messages: Annotated[list[BaseMessage],add_messages]
    question: str = Field(..., description="问题")
    documents : list[str] = Field(..., description="文档")
    max_transfor_count: int = Field(..., description="最大转换次数") #



    # data model class
class grade(BaseModel):
    """评分数据模型"""
    binary_score: str = Field(..., description="二分类评分")
