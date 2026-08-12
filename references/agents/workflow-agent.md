# Workflow、Agent 与框架选择

## 何时使用

用于判断是否需要 Agent、设计单/多 Agent 协作，或选择 LangChain、LlamaIndex、Dify。

## 核心知识

<!-- UNIT:AGT-001 -->
### Workflow 与 Agent 的选择（required）

步骤和分支可预先定义时优先确定性 Workflow；只有当任务需要根据中间结果动态选工具或规划时才使用 Agent。

执行步骤：

1. 列出可预知步骤和不确定决策
2. 先实现可测试 Workflow 基线
3. 只把必要决策交给模型
4. 设置停止条件和人工升级

掌握标准：同一任务能说明 Agent 带来的可量化收益，并证明不会无限循环。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-093](https://developers.llamaindex.ai/python/framework/)。

<!-- UNIT:AGT-005 -->
### 多 Agent 的收益门槛（advanced）

多 Agent 只适合可以清晰分工、并行或需要不同上下文隔离的任务；它会增加协调、成本和错误传播。

执行步骤：

1. 先建立单 Agent 或 Workflow 基线
2. 定义每个角色的输入输出
3. 限制共享状态
4. 测量质量、时延、成本与失败恢复

掌握标准：多 Agent 在代表任务上优于简单基线，且整合错误可检测。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-178](https://raw.githubusercontent.com/datawhalechina/hugging-multi-agent/main/README.md)。

<!-- UNIT:AGT-006 -->
### LangChain、LlamaIndex 与 Dify 的选择（advanced）

LangChain 偏模型与 Agent 组件，LlamaIndex 偏数据上下文与工作流，Dify 提供可视化应用与发布能力；应按团队能力、可控性和交付周期选择，接口会随版本变化。

执行步骤：

1. 用相同最小用例分别验证
2. 比较调试、测试、扩展、部署和许可
3. 固定版本并保存迁移说明
4. 核心业务规则留在可测试代码中

掌握标准：团队能解释为何选用某一框架，并在锁定版本上复现部署和回归测试。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-093](https://developers.llamaindex.ai/python/framework/), [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md), [SRC-103](https://docs.dify.ai/zh/home)。

## 实践

- 把同一客户报告审查任务分别实现为确定性 Workflow 和受限 Agent。
- 比较任务成功率、平均工具调用、P95 延迟、成本与无法恢复失败。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 所有流程都包装成 Agent
- 把随机规划用于强合规流程
- 用角色数量表现复杂度
- 多个 Agent 互相自由对话无终止条件
- 为简历堆叠所有框架
- 把低代码画布当完整工程治理

## 来源

- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-093](https://developers.llamaindex.ai/python/framework/)（primary）
- [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md)（primary-or-community）
- [SRC-103](https://docs.dify.ai/zh/home)（primary）
- [SRC-178](https://raw.githubusercontent.com/datawhalechina/hugging-multi-agent/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
