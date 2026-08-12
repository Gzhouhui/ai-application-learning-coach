# RAG、Agent 与故障排查面试

## 何时使用

用于系统设计、线上排障、框架选择和压力追问。

## 核心知识

<!-- UNIT:INT-002 -->
### RAG 系统设计面试框架（required）

回答 RAG 设计题应从业务目标和评测开始，再讲数据、权限、解析、检索、生成、引用、更新、观测与降级。

执行步骤：

1. 澄清用户和成功指标
2. 画在线与离线链路
3. 说明每层选择和替代方案
4. 给出评测、容量、安全和排错

掌握标准：能回答为什么这样分块、如何更新、如何防越权、错误时查哪层。

版本敏感：否；仍应以项目评测为准。来源：[SRC-066](https://www.mianshiya.com/bank/1906189461556076546/question/1909864020422012930), [SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey), [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)。

<!-- UNIT:INT-003 -->
### Agent 系统设计面试框架（required）

回答 Agent 题要先判断是否需要 Agent，再说明状态、工具契约、规划、权限、预算、审批、观测和兜底。

执行步骤：

1. 给出 Workflow 基线
2. 指出模型决策点
3. 说明工具和状态契约
4. 设计停止、审批与失败恢复
5. 给出评测方案

掌握标准：能解释为何不用更简单流程，并处理重复调用、无限循环和越权追问。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-090](https://www.mianshiya.com/bank/1906189461556076546/question/1906192366640078850), [SRC-097](https://raw.githubusercontent.com/datawhalechina/agent-tutorial/main/README.md)。

<!-- UNIT:INT-004 -->
### 线上故障定位面试框架（required）

AI 故障应按请求契约、权限、数据、检索、模型、工具、基础设施和版本逐层排查，先复现和止损，再定位和修复。

执行步骤：

1. 确认影响范围和最近变更
2. 关联 trace、日志和指标复现
3. 逐层隔离变量
4. 降级或回滚止损
5. 补测试和监控防复发

掌握标准：面对模糊故障能提出有序检查项、证据和止损动作。

版本敏感：是；使用前查当前官方文档。来源：[SRC-047](https://www.mianshiya.com/bank/1821834636175642625/question/1821834636393746433), [SRC-058](https://developers.openai.com/api/reference/overview), [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)。

## 实践

- 在 10 分钟内完成企业知识库白板设计，再接受权限、更新、容量和评测追问。
- 模拟一次 Agent 重复写入故障：先止损，再基于 trace 分层定位，最后补测试。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 从向量数据库品牌开始
- 只画 happy path
- 从多 Agent 架构开始
- 只讲框架 API
- 直接归因模型幻觉
- 边排查边改多个变量

## 来源

- [SRC-047](https://www.mianshiya.com/bank/1821834636175642625/question/1821834636393746433)（secondary）
- [SRC-058](https://developers.openai.com/api/reference/overview)（primary）
- [SRC-066](https://www.mianshiya.com/bank/1906189461556076546/question/1909864020422012930)（secondary）
- [SRC-073](https://www.cnblogs.com/xiaoqi/p/18075992/rag-survey)（secondary）
- [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)（primary）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-090](https://www.mianshiya.com/bank/1906189461556076546/question/1906192366640078850)（secondary）
- [SRC-097](https://raw.githubusercontent.com/datawhalechina/agent-tutorial/main/README.md)（primary-or-community）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
