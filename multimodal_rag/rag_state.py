from typing import Literal, Optional, List, Dict

from langgraph.graph import MessagesState


class MultimodalRagState(MessagesState):

    """状态数据结构类"""
    input_type: Literal["has_text","only_image"] #用户输入
    context_retrieved: Optional[List[Dict[str, str]]] #从向量数据库中检索到的文本
    images_retrieved: Optional[List[Dict[str, str]]] # 向量数据库中检索到的图片的path
    needs_retrieve: Optional[ bool] = False
    evaluate_score: Optional[float] = None
    final_response: Optional[str] = None

    input_image: Optional[str] = None #用户输入的图片 需要转化base64
    input_text: Optional[str] = None

    user:str="user"