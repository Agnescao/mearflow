from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver

from multimodal_rag.rag_state import MultimodalRagState

# short term memory
checkpointer = InMemorySaver ()
# long term memory
# postgresql uri format: postgresql://username:password@host:port/database
DB_URI = "postgresql://username:password@host:port/database"
with PostgresSaver (DB_URI) as store:




def process_input (state:MultimodalRagState,config:RunnableConfig):
    # process input
    """process user input"""
    user_name = config['configurable'].get('user_name','Anonymous')
    last_message = state['messages'][-1]


    output = {
        'user_name':user_name,
        'input_type':last_message['content'],
        'text_content':last_message['id'],
        'image_url':last_message['type'],

    }
    return output
