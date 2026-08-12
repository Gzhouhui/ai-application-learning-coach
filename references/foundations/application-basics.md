# AI 应用工程基础

## 何时使用

用于建立 AI 应用的系统观，学习模型 API、结构化输出、上下文预算和模型选型。

## 核心知识

<!-- UNIT:FND-001 -->
### AI 应用不是一次模型调用（required）

可交付的 AI 应用由业务契约、上下文、模型、工具、数据、评测、权限和运行保障共同组成；模型只是其中一个非确定性组件。

执行步骤：

1. 画出输入、决策、工具、数据与输出链路
2. 给每个非确定性节点定义校验和兜底
3. 用真实业务样本跑通端到端闭环

掌握标准：能用架构图解释失败发生在哪一层，并展示一次可复现的端到端运行。

版本敏感：否；仍应以项目评测为准。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)。

<!-- UNIT:FND-002 -->
### Token、上下文窗口与预算（required）

上下文窗口是一次请求可处理的信息预算，不等于长期记忆；输入、输出、工具结果和历史都会争用预算。

执行步骤：

1. 估算固定提示、用户输入、检索片段和输出预算
2. 设置截断、摘要或检索策略
3. 记录 token、延迟和成本

掌握标准：给定一段长会话，能提出不丢失关键约束的压缩方案并测量前后成本。

版本敏感：否；仍应以项目评测为准。来源：[SRC-041](https://huggingface.co/learn/llm-course/zh-CN/chapter1/4), [SRC-058](https://developers.openai.com/api/reference/overview)。

<!-- UNIT:FND-003 -->
### 模型 API 选择与封装（required）

把模型 API 封装成供应商无关的应用接口，按质量、延迟、成本、上下文、工具能力和数据政策进行可复现选型。

执行步骤：

1. 冻结一组代表性任务
2. 对候选模型运行同一评测
3. 通过适配层隔离鉴权、请求和错误
4. 保留请求 ID、用量和版本

掌握标准：替换模型供应商时业务层无需重写，且评测结果可比较。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-060](https://api-docs.deepseek.com/)。

<!-- UNIT:FND-004 -->
### 结构化输出与校验（required）

需要被程序消费的模型输出必须有显式 schema、解析校验、失败重试和业务级约束；合法 JSON 不代表业务正确。

执行步骤：

1. 定义字段、类型、枚举和必填项
2. 在服务端解析并校验
3. 区分可重试格式错误与不可重试业务错误
4. 保留失败样本进入评测集

掌握标准：对缺字段、错类型、越权值和语义冲突均有自动测试。

版本敏感：是；使用前查当前官方文档。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-058](https://developers.openai.com/api/reference/overview)。

<!-- UNIT:FND-005 -->
### 模型选型的任务路由（advanced）

简单执行、复杂规划、长上下文和低延迟请求可采用不同模型或配置，但路由必须由评测数据而非直觉驱动。

执行步骤：

1. 按任务风险和复杂度分桶
2. 为每桶定义质量与成本门槛
3. 离线评测后小流量上线
4. 监控漂移并保留回退

掌握标准：路由策略在同等质量下能降低成本或延迟，且失败时可回退。

版本敏感：是；使用前查当前官方文档。来源：[SRC-184](https://developers.openai.com/api/docs/guides/reasoning-best-practices), [SRC-058](https://developers.openai.com/api/reference/overview)。

## 实践

- 实现一个 `/extract` API：输入客户需求文本，输出经 schema 校验的需求对象。
- 固定 20 条样本，对两个模型配置比较成功率、P95 延迟与单任务成本。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 把 Demo 当生产系统
- 只优化提示词而没有评测和兜底
- 盲目塞入全部文档
- 截断后不做答案回归
- 根据排行榜直接选型
- 把模型名硬编码在业务逻辑
- 用正则提取任意自然语言
- 只验证 JSON 语法
- 默认把所有请求交给最强模型
- 只比较平均分不看高风险样本

## 来源

- [SRC-041](https://huggingface.co/learn/llm-course/zh-CN/chapter1/4)（primary）
- [SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering)（primary）
- [SRC-058](https://developers.openai.com/api/reference/overview)（primary）
- [SRC-060](https://api-docs.deepseek.com/)（primary）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-184](https://developers.openai.com/api/docs/guides/reasoning-best-practices)（primary）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
