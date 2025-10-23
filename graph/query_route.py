# 查询的动态路由， 根据用户的问题，决策采用哪种检索策略（web search , vector store
from typing import Literal

from openai import BaseModel


class RouteNode(BaseModel):
    datasource: Literal["vectorstore", "websearch"]