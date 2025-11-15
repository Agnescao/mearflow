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

        schema.add_field("text", datatype=DataType.VARCHAR, max_length=6000, enable_analyzer=True, #用于全文检索
                         analyzer_params={"tokenizer": "jieba", "filter": [""]})
        schema.add_field("category", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("source", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("filename", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("filetype", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("title", datatype=DataType.VARCHAR, max_length=1000)
        schema.add_field("category_depth", datatype=DataType.INT64)
        schema.add_field("sparse", datatype=DataType.SPARSE_FLOAT_VECTOR)# 向量字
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
                               params={"inverted_index_algo": 'DAAT_MAXSCORE', "bm25_k1": 1.2, # 1.2-2.0 tf 的饱和度： 默认1.2-2.0， tf越小越相似， 高频词的贡献越大，词频影响越线性，饱和度增长越慢
                                       "bm25_b": 0.75 # 0.75-1.0 词频的权重， 默认0.75，⽂档⻓度归⼀化 文档长度的影响越大，对长文档的影响越小， 通俗来说， 控制长篇大论相对于言简意赅的劣势有多大， 在于避免长文档仅仅因为包含更多词汇而在相似度计算中占据不公平的优势
                                       # TF-IDF
                                       # BM25 是⼀种⼴泛使⽤的⽂本相关性测量⽅法，专⻔⽤于全⽂检索。它结合了以下三个关键因素：
                                       # • 术语频率 (TF)：衡量术语在⽂档中出现的频率。虽然较⾼的频率通常表⽰较⾼的重要性，但 BM25
                                       # 使⽤饱和参数k1来防⽌过于频繁的术语主导相关性得分。
                                       # • 反向⽂档频率（IDF）：反映术语在整个语料库中的重要性。在较少⽂档中出现的术语会获得较⾼
                                       # 的 IDF 值，这表明其对相关性的贡献更⼤。
                                       # • ⽂档⻓度归⼀化：较⻓的⽂档由于包含较多的术语，往往得分较⾼。BM25 通过对⽂档⻓度进⾏归
                                       # ⼀化处理来减轻这种偏差，参数b 控制这种归⼀化处理的强度。
                                       })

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