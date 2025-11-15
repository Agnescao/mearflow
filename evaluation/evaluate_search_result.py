
class RagEvaluator:
    """Class to evaluate the performance of RAG."""
    def __init__(self, evaluator_llm,evaluator_embedding_model):
        self.evaluator_llm = evaluator_llm #推理模型
        self.evaluator_embedding_model = evaluator_embedding_model #嵌入模型



    async def evaluate_rag(self, question,context:List[dict], rag_result:str,reference_answer:str):
        #创建样本
        sample = SingleTurnSample()
        #2. 初始化评估指标

        if reference_answer:
            # 如果存在参考答案，则初始化指标为LLMContextPrecisionWithReferenceAnswer
