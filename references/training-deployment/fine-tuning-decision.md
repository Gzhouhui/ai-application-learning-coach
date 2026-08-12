# 微调决策、PEFT 与量化

## 何时使用

用于判断 Prompt/RAG/工具/微调路线，或评估 LoRA、PEFT 和量化。

## 核心知识

<!-- UNIT:TRD-001 -->
### Prompt、RAG、工具与微调的决策（required）

格式和指令问题先用 Prompt；外部或更新知识用 RAG；确定性动作使用工具；稳定重复的行为差距且有高质量数据时才考虑微调。

执行步骤：

1. 先定义失败类型和评测
2. 建立最简单基线
3. 逐层增加 RAG 或工具
4. 只有评测证明行为差距时试验微调

掌握标准：能用证据说明当前问题属于知识、行为、工具还是系统问题。

版本敏感：是；使用前查当前官方文档。来源：[SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering), [SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain), [SRC-135](https://huggingface.co/docs/peft/en/index)。

<!-- UNIT:TRD-002 -->
### PEFT/LoRA 微调（advanced）

PEFT 只训练少量适配参数以降低资源需求，但数据质量、基座许可、训练评测和推理适配仍不可省略。

执行步骤：

1. 明确基座模型与许可
2. 清洗并划分训练/验证/测试
3. 建立未微调基线
4. 训练适配器并评测遗忘和安全
5. 记录可复现配置

掌握标准：在独立测试集上稳定优于基线，且没有明显能力或安全回退。

版本敏感：是；使用前查当前官方文档。来源：[SRC-135](https://huggingface.co/docs/peft/en/index), [SRC-136](https://raw.githubusercontent.com/hiyouga/LLaMA-Factory/main/README.md)。

<!-- UNIT:TRD-003 -->
### 量化的质量与硬件权衡（advanced）

量化用较低精度降低内存和计算需求，但收益依硬件、模型、算法与工作负载而变，必须测精度、吞吐和兼容性。

执行步骤：

1. 记录原精度基线
2. 选择受部署框架支持的量化格式
3. 运行任务评测和性能压测
4. 检查长上下文与特殊任务回退

掌握标准：目标硬件上显存或吞吐改善达到门槛，关键任务质量仍合格。

版本敏感：是；使用前查当前官方文档。来源：[SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md), [SRC-143](https://raw.githubusercontent.com/IST-DASLab/gptq/main/README.md), [SRC-145](https://arxiv.org/pdf/2306.01116)。

## 实践

- 对一个失败场景先分类为知识、行为、工具或系统问题，再选择最小方案。
- 有合规数据时，建立基线后做一次小规模 PEFT 或量化实验并报告质量、显存与吞吐。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 遇到幻觉就微调
- 用微调注入频繁更新的知识
- 训练集上效果好就上线
- 把未经授权数据用于微调
- 只比较模型文件大小
- 不同量化方案不做任务评测

## 来源

- [SRC-052](https://developers.openai.com/api/docs/guides/prompt-engineering)（primary）
- [SRC-064](https://huggingface.co/learn/cookbook/zh-CN/rag_zephyr_langchain)（primary）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- [SRC-135](https://huggingface.co/docs/peft/en/index)（primary）
- [SRC-136](https://raw.githubusercontent.com/hiyouga/LLaMA-Factory/main/README.md)（primary-or-community）
- [SRC-143](https://raw.githubusercontent.com/IST-DASLab/gptq/main/README.md)（primary-or-community）
- [SRC-145](https://arxiv.org/pdf/2306.01116)（primary）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
