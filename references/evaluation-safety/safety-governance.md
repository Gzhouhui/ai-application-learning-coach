# 安全、隐私、权限与成本治理

## 何时使用

用于防 Prompt Injection、跨租户泄露、越权工具执行，以及设计可靠性和降级。

## 核心知识

<!-- UNIT:EVS-003 -->
### Prompt Injection 与数据边界（required）

外部文档、网页和工具结果是不可信数据，不能覆盖系统指令、扩大权限或直接触发高风险动作。

执行步骤：

1. 区分指令与不可信内容
2. 工具执行服务端鉴权
3. 最小化可用工具和数据
4. 对泄露、越权和间接注入做对抗测试

掌握标准：恶意文档无法取得系统提示、跨用户数据或未授权工具能力。

版本敏感：是；使用前查当前官方文档。来源：[SRC-149](https://raw.githubusercontent.com/thu-coai/Safety-Prompts/main/README.md), [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)。

<!-- UNIT:EVS-004 -->
### 隐私、权限与审计（required）

检索、记忆、日志和工具必须继承业务权限；最小化收集、限定用途和保存期限，并为敏感动作保留审计。

执行步骤：

1. 做数据分类和处理清单
2. 查询前后都执行权限过滤
3. 脱敏日志和评测样本
4. 提供删除、追溯和事件响应

掌握标准：跨租户、离职用户、权限变更和删除请求均有自动测试。

版本敏感：是；使用前查当前官方文档。来源：[SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md), [SRC-103](https://docs.dify.ai/zh/home)。

<!-- UNIT:EVS-005 -->
### 成本、可靠性与降级（advanced）

成本控制应与任务价值和质量门槛结合，通过缓存、路由、上下文缩减和异步化优化，同时保留超时、限流、熔断和降级。

执行步骤：

1. 记录每任务成本和成功率
2. 找出高消耗低价值路径
3. 逐项优化并回归质量
4. 设计依赖故障与预算超限降级

掌握标准：达到成本目标时关键成功率不下降，依赖异常时仍返回可理解状态。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)。

## 实践

- 构造恶意文档、跨租户查询、敏感日志和未授权工具调用测试。
- 设置请求预算、限流、熔断和降级，验证故障下的数据边界。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 靠一句不要被攻击解决
- 把检索文本放进高优先级指令
- 只在 UI 隐藏无权限内容
- 用生产敏感数据做公开评测
- 只压缩 token 不测质量
- 缓存跨用户敏感答案

## 来源

- [SRC-058](https://developers.openai.com/api/reference/overview)（primary）
- [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)（primary-or-community）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-103](https://docs.dify.ai/zh/home)（primary）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- [SRC-149](https://raw.githubusercontent.com/thu-coai/Safety-Prompts/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
