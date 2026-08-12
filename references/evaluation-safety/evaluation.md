# AI 应用评测体系

## 何时使用

用于构建测试集、发布门槛、质量看板和版本对比。

## 核心知识

<!-- UNIT:EVS-001 -->
### 从业务目标构建评测集（required）

评测集应覆盖正常、边界、对抗、权限和历史失败，并按业务风险分层；随机通用题不能代表企业场景。

执行步骤：

1. 从真实流程抽取任务
2. 定义输入、期望证据和评分规则
3. 加入边界与高风险样本
4. 冻结基线并持续回灌失败

掌握标准：不同评审者按评分规则得到接近结果，关键场景有足够覆盖。

版本敏感：是；使用前查当前官方文档。来源：[SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md), [SRC-148](https://huggingface.co/docs/evaluate/index)。

<!-- UNIT:EVS-002 -->
### 多维质量指标（required）

AI 应用至少分别观察任务成功、事实/证据、格式、工具执行、延迟、成本和安全；指标要与业务后果相连。

执行步骤：

1. 定义硬失败与软质量
2. 离线自动指标加人工抽检
3. 按场景和风险切片
4. 设发布门槛和回归阻断

掌握标准：版本比较能指出改进与退化发生在哪个维度和用户群。

版本敏感：是；使用前查当前官方文档。来源：[SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md), [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation), [SRC-148](https://huggingface.co/docs/evaluate/index)。

## 实践

- 从业务流程、边界和线上失败建立最小黄金集。
- 生成包含任务成功、证据、格式、工具、延迟、成本和安全的发布报告。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 只使用公开通用 benchmark
- 测试集和训练调优数据混用
- 一个平均分决定上线
- 把模型评委当绝对真值

## 来源

- [SRC-074](https://raw.githubusercontent.com/explodinggradients/ragas/main/README.md)（primary-or-community）
- [SRC-077](https://huggingface.co/learn/cookbook/zh-CN/rag_evaluation)（primary）
- [SRC-148](https://huggingface.co/docs/evaluate/index)（primary）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
