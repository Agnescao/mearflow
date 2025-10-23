from langchain_milvus import BM25BuiltInFunction
from pymilvus.client.types import FunctionType

from pymilvus import IndexType, MilvusClient, Function, DataType
import langchain_milvus

from utils.env_utils import MILVUS_URI, COLLECTION_NAME
from llms.embeddings_model import bge_embedding
from vector_store.markdown_parser import MarkdownParser


class MilvusVectorSave:
    """Class to handle saving vectors to Milvus database."""

    def __init__(self):
        """Initialize the MilvusVectorSave class.

        This method sets up the connection to the Milvus server and prepares the collection.
        """
        self.vector_store_saved: langchain_milvus.Milvus = None


    def create_collection(self):
        """Create a new collection in Milvus."""
        client = MilvusClient(MILVUS_URI)
        schema = client.create_schema()
        schema.add_field("id", "int64", is_primary=True, auto_id=True)

        schema.add_field("text", datatype=DataType.VARCHAR, max_length=6000, enable_analyzer=True,
                         analyzer_params={"tokenizer": "jieba", "filter": [""]})
        schema.add_field("category", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("source", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("filename", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("filetype", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("title", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("category_depth", datatype=DataType.INT64)
        schema.add_field("sparse", datatype=DataType.SPARSE_FLOAT_VECTOR)
        schema.add_field("dense", datatype=DataType.FLOAT_VECTOR, dim=512)

        bm25 = Function(
            name="text_bm25_emb",  # Function name
            input_field_names=["text"],  # Name of the VARCHAR field containing raw text data
            output_field_names=["sparse"],
            # Name of the SPARSE_FLOAT_VECTOR field reserved to store generated embeddings
            function_type=FunctionType.BM25,  # Set to `BM25`
        )

        schema.add_function(bm25)
        index_params = client.prepare_index_params()

        index_params.add_index(field_name="sparse",index_name="sparse_inverted_index", index_type=IndexType.FLAT, metric_type="BM25",
                               params={"inverted_index_algo": 'DAAT_MAXSCORE', "bm25_k1": 1.2, "bm25_b": 0.75})

        index_params.add_index(field_name="dense", index_name="dense_inverted_index", index_type=IndexType.HNSW, metric_type="IP",
                               params={"M": 16, "efConstruction": 64}) # M :邻接节点数, efConstruction: 搜索范围

        if COLLECTION_NAME in client.list_collections():
            # 先释放， 再删除索引，再删除collection
            client.release_collection(COLLECTION_NAME)
            client.drop_index(COLLECTION_NAME, "sparse_inverted_index")
            client.drop_index(COLLECTION_NAME, "dense_inverted_index")
            client.drop_collection(COLLECTION_NAME)

        client.create_collection(COLLECTION_NAME, schema, index_params)

    def create_connection(self):
        """Create a connection to the Milvus database."""
        self.vector_store_saved = langchain_milvus.Milvus(
            connection_args={"uri": MILVUS_URI},
            collection_name=COLLECTION_NAME,
            embedding_function=bge_embedding,
            builtin_function=BM25BuiltInFunction(),
            vector_field=['sparse', 'dense'],
            consistency_level="Strong",
            auto_id=True,

        )
    def add_documents(self, texts, metadatas):
        """Add documents to the Milvus database.

        Args:
            texts (list[str]): List of texts to add.
            metadatas (list[dict]): List of metadata dictionaries.
        """
        self.vector_store_saved.add_documents(texts, metadatas)





if __name__ == '__main__':
    # 解析文件内容
    file_path = r'D:\新建文件夹\PythonProject\searchDocAgent\md\tech_report_0tfhhamx.md'
    parser = MarkdownParser()
    docs = parser.parse_markdown_to_documents(file_path)

    # 写入Milvus数据库
    mv = MilvusVectorSave()
    mv.create_collection()
    mv.create_connection()
    mv.add_documents(docs)

    client = mv.vector_store_saved.client
    # 得到表结构
    desc_collection = client.describe_collection(
        collection_name=COLLECTION_NAME
    )
    print('表结构是: ', desc_collection)

    # 得到当前表的，所有的index
    res = client.list_indexes(
        collection_name=COLLECTION_NAME
    )
    print('表中的所有索引：', res)

    if res:
        for i in res:
            # 得到索引的描述
            desc_index = client.describe_index(
                collection_name=COLLECTION_NAME,
                index_name=i
            )
            print(desc_index)

    result = client.query(
        collection_name=COLLECTION_NAME,
        filter="category == 'Title'",  # 查询 category == 'Title' 的所有数据
        output_fields=['text', 'category', 'filename']  # 指定返回的字段
    )

    print('测试 过滤查询的结果是: ', result)