from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import create_retriever_tool

from llms import llm
from vector_store.milvus_db import MilvusVectorSave
""" 通过RAG方式，创建一个agent，能够调用向量检索工具，有大模型决定是否需要调用rag 工具, 如果需要调用，就调用向量检索工具，并且返回结果进行评测"""
#
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个智能助手，尽可能的调用工具回答用户的问题"),
    MessagesPlaceholder(variable_name="chat_history"),  # 添加历史对话, 用于存储历史对话 记录
    ("human", "{input}"),
    MessagesPlaceholder(variable_name='agent_scratchpad', optional=True),  # 用于存储agent中间思考过程的临时数据

])

mv =MilvusVectorSave()
mv.create_collection()

# 创建向量检索器
retriever = mv.vector_store_saved.as_retriever(search_type="mmr",  # 使用mmr进行检索
                                               search_kwargs={"k": 3, "lambda_mult": 0.5})

# 创建检索工具

retriever_tool = create_retriever_tool(retriever,"rag_retriever", "使用检索工具进行检索")
agent = create_tool_calling_agent(llm, [retriever_tool], prompt)

executor = AgentExecutor(agent=agent, tools=[retriever_tool], memory=agent.memory)

response = executor.invoke({'input':'请使用检索工具，从tech_report_0tfhhamx.md文件中，找出关于机器学习的内容'},config={'session_id': 'test123'})