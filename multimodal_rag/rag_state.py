from typing import Literal, Optional, List, Dict

from langgraph.graph import MessagesState


class MultimodalRagState(MessagesState):

    """状态数据结构类"""
    input_type: Literal["has_text","only_image"]
    context_retrieved: Optional[List[Dict[str, str]]] #
    images_retrieved: Optional[List[Dict[str, str]]] # path
    needs_retrieve: Optional[ bool] = False
    evaluate_score: Optional[float] = None
    final_response: Optional[str] = None

    input_image: Optional[str] = None
    input_text: Optional[str] = None

    user:str="user"