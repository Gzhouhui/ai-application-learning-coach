# RAG 数据与检索流水线

## 何时使用

用于建设企业知识库、文档问答、法规问答，以及定位解析、切块、召回、排序或引用问题。

## 核心知识

<!-- UNIT:RAG-001 -->
### RAG 数据摄取与可追溯性（required）

RAG 从文档解析、清洗、权限继承、分块、索引到更新是一条数据管道；引用必须能回到原文版本和位置。

执行步骤：

1. 保存文档 ID、版本、权限和来源
2. 按文档类型解析并做质量检查
3. 分块后保留父子关系和定位
4. 设计增量更新与删除

掌握标准：随机抽样可从检索片段回到原文，删除或改权后索引及时生效。

版本敏感：否；仍应以项目评测为准。来源：[SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain), [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)。

<!-- UNIT:RAG-002 -->
### 按语义和任务设计分块（required）

分块应平衡语义完整性、检索粒度和上下文成本；没有适合所有文档的固定字符数。

执行步骤：

1. 按标题、段落、表格或代码结构切分
2. 保留适量重叠和父级标题
3. 用真实问题测试召回
4. 针对跨块问题加入父子或邻接扩展

掌握标准：检索命中能包含回答所需最小充分证据，且冗余在预算内。

版本敏感：否；仍应以项目评测为准。来源：[SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain), [SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey)。

<!-- UNIT:RAG-003 -->
### Embedding 与向量检索（required）

Embedding 将文本映射为适合相似度检索的向量；效果受语言、领域、切块和索引参数影响，必须用任务数据评测。

执行步骤：

1. 固定代表性查询和相关文档
2. 比较向量模型与相似度
3. 设置 top-k 并检查漏召回
4. 版本化向量与重建流程

掌握标准：用 Recall@k 等指标和人工误差分析说明选择，而不是只展示相似度。

版本敏感：否；仍应以项目评测为准。来源：[SRC-061](https://huggingface.co/docs/transformers/main/en/model_doc/rag), [SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain)。

<!-- UNIT:RAG-004 -->
### 混合检索与查询改写（advanced）

关键词检索擅长精确实体，向量检索擅长语义相似；混合检索和受控查询改写可互补，但改写不能改变用户意图。

执行步骤：

1. 建立纯关键词和纯向量基线
2. 合并并归一化候选
3. 对缩写、实体和多跳问题做改写
4. 评测原查询与改写查询差异

掌握标准：混合方案在目标子集提升召回，且实体和权限语义未被改写破坏。

版本敏感：否；仍应以项目评测为准。来源：[SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey), [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)。

<!-- UNIT:RAG-005 -->
### Rerank 与上下文装配（advanced）

Rerank 对初召回候选做更精细相关性排序；上下文装配还需去重、排序、长度控制和来源标注。

执行步骤：

1. 先取得较高召回候选
2. 用 reranker 重排
3. 去除重复或冲突片段
4. 按答案所需顺序组装并保留引用

掌握标准：在固定召回集上比较 nDCG/MRR 或人工相关性，并测量额外延迟。

版本敏感：否；仍应以项目评测为准。来源：[SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey), [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)。

<!-- UNIT:RAG-006 -->
### 基于证据回答与引用（required）

生成器应区分检索证据与自身推断；证据不足、冲突或过期时应说明限制，而不是补全一个流畅答案。

执行步骤：

1. 把证据与指令分区
2. 要求关键结论绑定来源
3. 检测无证据陈述
4. 为不足和冲突设计拒答或升级路径

掌握标准：引用能支持对应结论，移除证据后模型不会继续声称同一事实。

版本敏感：否；仍应以项目评测为准。来源：[SRC-061](https://huggingface.co/docs/transformers/main/en/model_doc/rag), [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)。

## 实践

- 用 10 份不同格式文档构建带权限和引用定位的最小知识库。
- 比较关键词、向量、混合检索与 rerank；保存每种方案的召回失败样本。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 只导入不更新
- 解析失败仍进入索引
- 统一按长度暴力切
- 只看切块大小不看召回样本
- 更高维就一定更好
- 更换向量模型但不重建索引
- 无条件扩写查询
- 融合分数未经校准
- 用 rerank 弥补根本漏召回
- 相关性高但来源无权限
- 只在答案末尾罗列链接
- 把模型常识当企业知识

## 来源

- [SRC-061](https://huggingface.co/docs/transformers/main/en/model_doc/rag)（primary）
- [SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain)（primary）
- [SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey)（secondary）
- [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)（primary）
- [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
