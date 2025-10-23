## MMR算法简介

MMR（Maximal Marginal Relevance，最大边缘相关性）是一种信息检索算法，用于在保证检索结果相关性的同时增加结果的多样性。

### 算法特点

- **平衡相关性和多样性**：避免返回过于相似的结果
- **增量选择过程**：逐步选择最相关且最具多样性的文档
- **可调节参数**：通过`lambda`参数控制相关性和多样性的权衡

### 算法原理

MMR通过以下公式进行文档选择：

```
MMR = λ * Sim(Di, Q) - (1-λ) * max(Sim(Di, Dj))
```


其中：
- `Sim(Di, Q)`：文档Di与查询Q的相关性
- `Sim(Di, Dj)`：文档Di与已选文档Dj的相似度
- `λ`：相关性权重参数（0-1之间）

### 应用示例

```python
# 使用示例
def mmr_search_example():
    # 假设有一个向量数据库
    vector_store = MilvusVectorSave()
    
    # 使用MMR检索，λ=0.5平衡相关性和多样性
    results = vector_store.max_marginal_relevance_search(
        query="人工智能应用",
        k=5,           # 返回5个结果
        lambda_mult=0.5  # 相关性和多样性的平衡参数
    )
    
    return results
```


### 参数说明

- **lambda_mult值较高**（接近1）：更注重相关性，结果更集中
- **lambda_mult值较低**（接近0）：更注重多样性，结果更分散

MMR算法特别适用于需要避免重复内容、增加结果多样性的搜索场景。