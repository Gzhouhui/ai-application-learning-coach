# 生产可观测、部署与容量

## 何时使用

用于 Docker/Nginx 部署、日志审计、压测、灰度、回滚和现场故障排查。

## 核心知识

<!-- UNIT:ENG-005 -->
### 可观测性与审计（required）

AI 观测应关联请求、提示版本、模型、检索片段、工具调用、用量、延迟、错误和用户反馈，同时最小化敏感数据。

执行步骤：

1. 生成端到端 trace ID
2. 记录结构化阶段事件
3. 脱敏提示和工具参数
4. 建立质量、成本、延迟和错误面板

掌握标准：一次失败能从用户请求追到具体模型、检索和工具步骤，且日志不泄露密钥。

版本敏感：是；使用前查当前官方文档。来源：[SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md), [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)。

<!-- UNIT:ENG-006 -->
### Docker、反向代理与发布（required）

容器化应固定依赖和启动方式；反向代理处理 TLS、路由和基础限流，应用负责业务鉴权、健康检查、迁移和优雅停机。

执行步骤：

1. 使用固定版本和非 root 镜像
2. 区分存活与就绪检查
3. 配置超时、请求体和流式代理
4. 先迁移再灰度并准备回滚

掌握标准：新环境可一键复现，发布失败可回滚，长连接和健康检查符合预期。

版本敏感：是；使用前查当前官方文档。来源：[SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md), [SRC-117](https://raw.githubusercontent.com/ollama/ollama/main/README.md)。

<!-- UNIT:ENG-007 -->
### 生产容量与故障演练（advanced）

容量规划应基于并发、输入输出长度、首字延迟、吞吐、队列、显存和下游限额；平均延迟不足以代表生产风险。

执行步骤：

1. 采集真实长度和并发分布
2. 压测稳态与突发
3. 模拟模型、向量库和工具超时
4. 验证限流、降级、扩缩容和恢复

掌握标准：在目标峰值下满足 SLO，依赖故障时系统以预期方式降级。

版本敏感：是；使用前查当前官方文档。来源：[SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md), [SRC-129](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/master/README.md)。

## 实践

- 容器化最小 AI 服务并通过 Nginx 提供 TLS/流式代理；实现就绪检查和优雅停机。
- 对模型慢、向量库超时、工具 500、队列堆积和日志脱敏做故障演练。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 只记录最终答案
- 把完整企业文档写入普通日志
- 只写 Dockerfile 不做部署演练
- 把密钥打进镜像
- 用单请求 benchmark 估算容量
- 无限重试放大故障

## 来源

- [SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md)（primary-or-community）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md)（primary-or-community）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- [SRC-117](https://raw.githubusercontent.com/ollama/ollama/main/README.md)（primary-or-community）
- [SRC-129](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/master/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
