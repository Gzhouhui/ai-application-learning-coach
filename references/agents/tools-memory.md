# Agent 工具、状态、记忆与兜底

## 何时使用

用于设计工具调用、多轮状态、记忆、审批、预算和失败恢复。

## 核心知识

<!-- UNIT:AGT-002 -->
### 工具调用的契约与幂等（required）

工具必须有清晰输入输出 schema、权限、超时、错误语义和幂等策略；模型选择调用不等于工具可安全执行。

执行步骤：

1. 限制工具职责和参数
2. 服务端鉴权与校验
3. 为写操作加入幂等键和审批
4. 返回结构化错误供重试或终止

掌握标准：重复调用不会造成重复扣费或写入，越权参数在模型之外被拒绝。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)。

<!-- UNIT:AGT-003 -->
### 状态、短期记忆与长期记忆（required）

会话状态用于当前任务，长期记忆是经筛选、可更正、可删除的数据；两者都需要生命周期、来源和权限。

执行步骤：

1. 定义任务状态机
2. 只保存未来确实有用的信息
3. 记录来源、时间和用户范围
4. 提供纠错、过期和删除机制

掌握标准：新会话只召回相关且获授权的记忆，用户能查看和删除持久信息。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-093](https://developers.llamaindex.ai/python/framework/)。

<!-- UNIT:AGT-004 -->
### Agent 兜底、审批与预算（advanced）

Agent 必须受最大步数、时间、费用、工具白名单、审批点和失败回退约束，尤其是外部写入和高风险决策。

执行步骤：

1. 标注只读、可逆和高风险工具
2. 定义步数与成本预算
3. 高风险动作前请求确认
4. 异常时保存轨迹并回退到人工或确定性流程

掌握标准：压力测试中不会越权、无限循环或在不确定时执行破坏性动作。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-097](https://raw.githubusercontent.com/datawhalechina/agent-tutorial/main/README.md)。

## 实践

- 实现三个工具：只读查询、可逆草稿、高风险提交，并为后两者加入幂等与审批。
- 对重复调用、超时、恶意参数、跨用户记忆和无限循环编写测试。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 把数据库执行权直接给模型
- 工具错误只返回自然语言
- 把完整聊天永久保存
- 不同用户共享记忆空间
- 只靠系统提示禁止危险动作
- 重试没有上限

## 来源

- [SRC-058](https://developers.openai.com/api/reference/overview)（primary）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-093](https://developers.llamaindex.ai/python/framework/)（primary）
- [SRC-097](https://raw.githubusercontent.com/datawhalechina/agent-tutorial/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
