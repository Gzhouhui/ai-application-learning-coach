# AI 后端与全栈系统集成

## 何时使用

用于 FastAPI/Java Spring Boot 集成、数据库/缓存/队列设计以及流式接口开发。

## 核心知识

<!-- UNIT:ENG-001 -->
### AI 后端 API 的分层（required）

AI 服务应把业务 API、编排、模型适配、检索、工具、存储和观测解耦，以便测试、替换和故障隔离。

执行步骤：

1. 先定义 HTTP 契约和错误码
2. 把模型供应商调用放入适配层
3. 对检索和工具使用接口注入
4. 为每层写单元和集成测试

掌握标准：可用桩替换模型运行大部分测试，并能单独定位一层故障。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-103](https://docs.dify.ai/zh/home)。

<!-- UNIT:ENG-002 -->
### Java/Spring Boot 与 Python AI 服务集成（required）

已有 Java 业务系统可保留交易、权限与领域逻辑，通过稳定 HTTP/消息契约调用 Python AI 服务；无需为 AI 全面重写技术栈。

执行步骤：

1. 定义版本化 DTO 和错误码
2. 设置超时、重试和熔断
3. 传递用户、权限与追踪 ID
4. 用契约测试验证双方

掌握标准：AI 服务不可用时核心业务可降级，跨服务请求可追踪且不重复写入。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-103](https://docs.dify.ai/zh/home)。

<!-- UNIT:ENG-003 -->
### 数据库、缓存与队列的职责（required）

关系库保存业务事实与配置，向量库服务语义检索，Redis 适合短期缓存或协调，队列承载异步长任务；不能互相随意替代。

执行步骤：

1. 按一致性和查询模式选择存储
2. 定义主数据和派生索引
3. 缓存设置键、TTL 和失效
4. 长任务入队并支持幂等和死信

掌握标准：重建缓存或向量索引不丢业务事实，重复消息不会产生重复结果。

版本敏感：否；仍应以项目评测为准。来源：[SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md), [SRC-103](https://docs.dify.ai/zh/home)。

<!-- UNIT:ENG-004 -->
### 流式输出、超时与取消（required）

流式响应改善首字延迟但不缩短总计算；服务仍需处理断连取消、背压、最终状态和部分输出审计。

执行步骤：

1. 选择 SSE 或 WebSocket 等契约
2. 分离首字和总时延指标
3. 客户端断开后取消下游任务
4. 完成时写最终状态并处理半成品

掌握标准：断开连接不会留下失控任务，客户端能区分完成、取消与失败。

版本敏感：是；使用前查当前官方文档。来源：[SRC-058](https://developers.openai.com/api/reference/overview), [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)。

## 实践

- 使用 Spring Boot 管理业务与权限，FastAPI 提供 AI 编排，通过版本化 DTO 和 trace ID 联调。
- 加入 Redis 缓存、异步任务状态和 SSE 流式输出，并测试超时、取消和幂等。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 在路由函数里写全部逻辑
- 测试必须调用真实付费模型
- 在 Java 与 Python 间共享数据库表作为接口
- 无超时同步等待长任务
- 把向量库当唯一数据源
- 缓存无失效策略
- 把流式当性能优化全部
- 异常时只中断连接不记录状态

## 来源

- [SRC-058](https://developers.openai.com/api/reference/overview)（primary）
- [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)（primary-or-community）
- [SRC-103](https://docs.dify.ai/zh/home)（primary）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
