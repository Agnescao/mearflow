from langchain_core.prompts import ChatPromptTemplate

# prompt for evaluation
system = f"你是一个校验文档是否是基于事实的检测员，请给出yes or no的二分评分标准"
hallucination_prompt =  ChatPromptTemplate.from_messages(
    input_variables=["question", "docs"],
    teamplate="""
    You are an evaluation on relevance of searched documents and user input .
    You are given a question and searched documents.
    You need to evaluate the relevance between the answer and the documents.
    You need to return a json object with the key "grade" and the value is a binary score "yes" or "no".
    Question: {question}
    Documents: {docs}
    Grade:
    """,)