import os

from dashscope.common.constants import DASHSCOPE_API_KEY_ENV
from dotenv import load_dotenv

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
ZHIPU_API_KEY = os.getenv('ZHIPU_API_KEY')
MINIMAX_API_KEY = os.getenv('MINIMAX_API_KEY')
ALIBABA_API_KEY = os.getenv('ALIBABA_API_KEY')
K2_API_KEY = os.getenv('K2_API_KEY')

K2_BASE_URL = os.getenv('K2_BASE_URL')
ALIBABA_BASE_URL = os.getenv('ALIBABA_BASE_URL')
MINIMAX_BASE_URL = os.getenv('MINIMAX_BASE_URL')
OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL')
DEEPSEEK_BASE_URL = os.getenv('DEEPSEEK_BASE_URL')

LOCAL_BASE_URL = os.getenv('LOCAL_BASE_URL')


XIAOBAI_API_KEY = os.getenv('XIAOBAI_API_KEY')
XIAOBAI_BASE_URL = os.getenv('XIAOBAI_BASE_URL')

DASHSCOPE_API_KEY = os.getenv(DASHSCOPE_API_KEY_ENV)
DASHSCOPE_BASE_URL = os.getenv('DASHSCOPE_BASE_URL')

MILVUS_URI = 'http://1.95.116.112:19530'

COLLECTION_NAME = 't_collection01'