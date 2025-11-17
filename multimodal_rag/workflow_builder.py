from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.graph import StateGraph

from multimodal_rag.rag_state import MultimodalRagState

# short term memory
checkpointer = InMemorySaver ()
# long term memory
# postgresql uri format: postgresql://username:password@host:port/database
DB_URI = "postgresql://username:password@host:port/database"
with PostgresSaver (DB_URI) as store:

    builder = StateGraph (MultimodalRagState,config:RunnableConfig
    )
def process_input (state:MultimodalRagState,config:RunnableConfig):
    # process input
    """process user input"""
    user_name = config['configurable'].get('user_name','Anonymous')
    last_message = state['messages'][-1]
    if isinstance(last_message,HumanMessage):
        #提取图片URl
        if last_message['type']=='image_url':
            state['input_image'] = last_message['image_url']
            state['input_type'] = 'only_image'
            state['needs_retrieve'] = True
            return output
        #提取文本
        elif last_message['type']=='text':
            state['input_text'] = last_message['content']
            state['input_type'] = 'has_text'
            state['needs_retrieve'] = True
            return output

    output = {
        'user_name':user_name,
        'input_type':last_message['content'],
        'text_content':last_message['id'],
        'image_url':last_message['type'],

    }
    return output
