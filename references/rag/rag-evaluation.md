# RAG 评测、排错与 GraphRAG 边界

## 何时使用

用于回答“RAG 效果不好怎么办”、建立发布门槛，或评估关系密集、多跳与全局问题。

## 核心知识

<!-- UNIT:RAG-007 -->
### RAG 分层评测与排错（required）

RAG 应拆分评测解析、召回、排序、上下文和生成，避免用最终答案分数掩盖具体故障层。

执行步骤：

1. 构建带相关证据的查询集
2. 测召回和排序
3. 测忠实性与答案正确性
4. 按查询类型切片并记录失败
5. 把线上失败回灌评测集

掌握标准：面对错误答案能用指标和样本定位到摄取、检索、排序或生成层。

版本敏感：是；使用前查当前官方文档。来源：[SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md), [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)。

<!-- UNIT:RAG-008 -->
### GraphRAG 的适用边界（research）

GraphRAG 通过从非结构化文本构建结构化关系支持全局或多跳探索，但索引成本高、实现和版本变化快，不是普通问答的默认方案。

执行步骤：

1. 先证明基线 RAG 在关系型或全局问题上不足
2. 从小数据集试验图构建
3. 比较答案质量、索引成本和更新复杂度
4. 确认可运维后再扩大

掌握标准：目标问题集上相对基线有显著收益，且成本和更新 SLA 可接受。

版本敏感：是；使用前查当前官方文档。来源：[SRC-083](https://raw.githubusercontent.com/microsoft/graphrag/main/README.md)。

## 实践

- 建立 30 条含证据定位的评测集，分层测 Recall@k、引用支持、答案正确性和延迟。
- 选择 5 条基线 RAG 明确失败的关系问题，小规模比较 GraphRAG 的收益和索引成本。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 只用一个总分
- 完全依赖另一个 LLM 打分
- 看到知识图谱就使用
- 忽略官方项目的演示和版本警告

## 来源

- [SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md)（primary-or-community）
- [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)（primary）
- [SRC-083](https://raw.githubusercontent.com/microsoft/graphrag/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
