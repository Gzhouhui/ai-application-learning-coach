# Prompt 与 Context Engineering

## 何时使用

用于改进模型行为、结构化输出、长会话上下文和提示版本回归。

## 核心知识

<!-- UNIT:PCT-001 -->
### Prompt 是可测试的行为契约（required）

有效提示应明确目标、上下文、约束、输出格式和成功条件；提示只是系统控制面之一，不能代替数据、权限或代码校验。

执行步骤：

1. 先写任务输入输出契约
2. 提供必要上下文与反例
3. 约束格式和拒答条件
4. 用固定评测集做回归

掌握标准：修改提示后，关键样本成功率不下降且失败模式可解释。

版本敏感：是；使用前查当前官方文档。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-055](https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/README.md)。

<!-- UNIT:PCT-002 -->
### Context Engineering（required）

上下文工程决定在正确时刻给模型哪些指令、事实、工具结果和历史，并控制顺序、可信度与信息预算。

执行步骤：

1. 列出每类上下文的来源和有效期
2. 只注入与当前决策相关的信息
3. 标记来源与冲突
4. 对长会话进行摘要或按需检索

掌握标准：能证明删掉无关上下文后质量不降、延迟和成本下降。

版本敏感：是；使用前查当前官方文档。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-093](https://developers.llamaindex.ai/python/framework/)。

<!-- UNIT:PCT-003 -->
### 少样本示例的选择（required）

示例用于编码难以言明的格式或决策边界，应代表真实分布并包含容易出错的边界，而非只展示理想答案。

执行步骤：

1. 从失败日志选边界样本
2. 统一示例格式
3. 比较零样本和少样本结果
4. 防止示例中的事实被误当当前事实

掌握标准：至少在一个薄弱子集上显示稳定提升，且无明显过拟合。

版本敏感：否；仍应以项目评测为准。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-054](https://www.promptingguide.ai/zh)。

<!-- UNIT:PCT-004 -->
### 提示词版本与回归（advanced）

提示、模型、工具 schema 和检索配置共同决定行为，必须成组版本化并通过离线评测、灰度和回滚管理。

执行步骤：

1. 为配置生成版本号
2. 记录变更原因和预期影响
3. 运行固定集与新增失败集
4. 灰度发布并保留旧版本

掌握标准：任一线上结果可追溯到模型、提示、工具和知识版本。

版本敏感：是；使用前查当前官方文档。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md)。

## 实践

- 为同一抽取任务编写输入输出契约、零样本提示和含边界示例的少样本提示。
- 建立提示版本表，对每次改动运行固定评测并记录退化。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 堆砌角色和形容词
- 用提示词实现安全权限
- 把知识库全量拼接
- 让旧对话覆盖当前明确指令
- 复制大量相似示例
- 示例标签本身未经复核
- 直接在线编辑提示
- 只看几条人工体验

## 来源

- [SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering)（primary）
- [SRC-054](https://www.promptingguide.ai/zh)（unknown）
- [SRC-055](https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/README.md)（primary-or-community）
- [SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md)（primary-or-community）
- [SRC-093](https://developers.llamaindex.ai/python/framework/)（primary）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
