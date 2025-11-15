### RAG Vector Database
如果用户输入的pdf文件中有多个表格，或者图片， 内容风格比较丰富，那么可以使用RAG模型进行向量化。
dots.orc 2025-8-21小红书发布的模型 文档解析模型
vllm部署小红书模型到云平台
## milvus
标量检索只能通过过滤或者条件筛选，无法进行向量检索。

混合检索 hybrid search rag项目中再看看细节 

全文检索 稀疏向量， 通过建立索引，倒排索引BM25算法
图片检索不可能做全文检索，通过dense vector 需要传入图片，然后进行向量化，然后进行向量检索。

通过mutilmodal-embedding model 将图片前后的文本和图片本身进行向量化，然后进行向量检索。
get_surrounding_text_content 围绕图片前后的文本进行向量化  大模型可以写 遍历文本字典，List<Document> 判断图片位置前面的一个文本

新langchain 27节课的内容就是图片检索构建prompt 然后交给上面的大模型拿到text cotent，然后向量化之后 存储到milvus中，其中milvus text columns不再是图片两个字，而是图片的文字描述了

1. 如何切割pdf数据
2. 如果很多文档需要同时解析 split 可以使用多线程
2. 如果pdf数据内容更新了， 如何更新milvus 中的数据， 通过过滤查询把text 包含pdf 名字的内容的row全部删掉， 课上是把所有pdf数据都删掉，重新插入（rag 课程23-25）
3. 将PDF更新部分的数据向量化并同步到Milvus中的流程可以按照以下步骤进行：

## 1. 检测PDF更新

- **版本控制**：记录每个PDF的版本号或最后修改时间，当检测到新版本时触发更新流程。
- **增量识别**：使用文本比较工具或差分算法（如difflib）找出新增或修改的部分。

## 2. 提取变更内容

- **页面级别更新**：如果PDF是以页面为单位更新，则提取变更的页面内容。
- **段落级别更新**：更精细地定位到具体段落或句子的变化。

```python
# 示例伪代码
def extract_updated_content(old_pdf, new_pdf):
    diff = compare_pdfs(old_pdf, new_pdf)
    updated_sections = parse_diff_to_sections(diff)
    return updated_sections
```


## 3. 向量化处理

- 对提取出的更新内容使用相同的嵌入模型（如BERT、Sentence-BERT等）进行向量化处理。
  
```python
# 示例伪代码
def vectorize_content(content):
    embeddings = embedding_model.encode(content)
    return embeddings
```


## 4. 更新Milvus数据库

### 删除旧向量（如有）
- 如果是替换操作，先从Milvus中删除与旧内容相关的向量数据。

### 插入新向量
- 将新的向量数据插入到Milvus中，并确保保留与原PDF内容的映射关系。

```python
# 示例伪代码
def update_milvus_collection(collection_name, updated_vectors, metadata):
    # 删除旧向量（可选）
    delete_old_vectors(collection_name, metadata['old_ids'])
    
    # 插入新向量
    insert_new_vectors(collection_name, updated_vectors, metadata)
```


## 5. 维护索引和元数据

- 确保Milvus中的索引是最新的，必要时重建索引。
- 更新相关的元数据表，记录更新的时间戳、版本等信息。

## 6. 验证一致性

- 在完成更新后，可以通过查询验证向量是否正确加载，并检查与原文档内容的一致性。

---

以上流程可以根据实际业务需求和技术栈做适当调整。例如，在大规模文档管理场景中，可能还需要引入队列机制来异步处理更新任务。

