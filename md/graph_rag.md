

### 微软 graph rag

## languageModelConfig
1. model, api_base, api_key,type,
2. token_encoder
3. parquet  file: community, entity, relation,report

## neo4j 图数据库
# 为什么要使用图数据库
1. 数据关系复杂场景
当数据之间存在复杂的多对多关系时，图数据库比传统关系型数据库更高效
避免了大量 JOIN 操作，查询性能更好
2. 实时关联分析
能够快速发现数据间的关联关系
适合社交网络、推荐系统等需要实时分析关联的场景
3. 灵活的数据模型
无需预先定义严格的表结构
可以动态添加节点和关系，适应业务变化
4. 直观的查询语言
使用如 Cypher 等声明式查询语言
查询语句更接近自然语言，易于理解和维护
5. 高性能遍历
对于图遍历操作（如查找最短路径）性能优异
时间复杂度不随数据量增长而显著下降
6. 典型应用场景
社交网络分析：好友关系、影响力分析
欺诈检测：识别异常交易模式
知识图谱：构建实体间的关系网络
推荐系统：基于用户行为和关联进行推荐
# 数据模型实际应用流程
1. community, entity, relation,report
2. 创建entity id 唯一性幂等， 避免相同语义内容不同语言或者不同字体的重复： 可以使用md5算法来确定唯一性doc, 
3. 正规性实体内容unicodedata.normalize
3. ![img_2.png](img_2.png)
4. 基于大模型LLM 图普抽取实体和关系 :llmgraphTransformer (model, nodes, relationships , nodes_properties) 最好带有with_structured_output(supported by openai,qwen-满血， ) 
5. 使用graphCypher 进行数据处理，比如数据查询 其中需要提供cypher model and prompt 从自然语言转换成cypher query， query 在执行得到结果
# 应用场景
## 金融场景中图数据库的应用

### 1. **风险管理**
- `欺诈检测`：通过分析交易模式和关联关系识别可疑活动
- `信用评估`：构建客户关系网络，评估信贷风险
- `合规监控`：追踪资金流向，满足反洗钱(AML)要求

### 2. **投资分析**
- `投资组合优化`：分析资产间的关联性和风险分散效果
- `市场影响分析`：研究不同金融产品间的相互影响
- `产业链分析`：构建企业间的供应链和业务关系网络

### 3. **客户关系管理**
- `客户360视图`：整合客户的所有交互和关系信息
- `推荐系统`：基于客户行为和偏好推荐金融产品
- `网络分析`：识别高价值客户和关键联系人

### 4. **监管报告**
- `资本充足率计算`：按照巴塞尔协议要求分析风险敞口
- `系统性风险监测`：监控金融机构间的关联风险
- `压力测试`：模拟不同情景下的风险传导路径

### 5. **交易分析**
- `算法交易`：分析市场参与者行为模式
- `价格发现`：研究资产定价的影响因素
- `流动性分析`：跟踪资金流动和市场深度

金融行业对数据一致性和事务处理要求很高，图数据库能够很好地满足这些需求，特别是在处理复杂关联关系方面具有显著优势。
### 反洗钱(AML)合规监控中图数据库的应用
1. 资金流向追踪
节点类型：
Customer（客户）
Account（账户）
Transaction（交易）
Bank（银行）
Country（国家/地区）
关系类型：
CUSTOMER_OWNS_ACCOUNT
ACCOUNT_TRANSACTS_WITH_ACCOUNT
BANK_LOCATED_IN_COUNTRY
2. 异常模式识别
   2.1 // 示例：查找环形交易模式（可能涉及洗钱）
   MATCH path = (a:Account)-[:TRANSACTS*3..5]->(a)
   RETURN path

    // 查找短时间内大额跨境转账
    MATCH (acc1:Account)-[t:TRANSACTS]->(acc2:Account)
    WHERE t.amount > 100000 AND acc1.country <> acc2.country
    AND t.timestamp > (timestamp() - 86400000)  // 24小时内
    RETURN acc1, t, acc2
3. 客户网络分析
受益人识别：通过 ULTIMATE_BENEFICIARY 关系追踪最终受益人
关联方筛查：识别与高风险客户有关联的账户
政治敏感人员(PEP)监控：标记与PEP相关的交易网络
4. 监管报告生成
可视化资金链路：为监管机构提供清晰的资金流向图
风险热力图：标识高风险地区和交易模式
审计轨迹：完整记录可疑交易的分析过程
5. 实时监控优势
毫秒级响应：实时检测可疑交易模式
复杂规则引擎：支持多维度规则组合
机器学习集成：结合图算法识别新型洗钱模式
图数据库特别适合AML场景，因为它能够高效处理账户间的复杂关系网络，并快速识别异常的资金流动模式

 