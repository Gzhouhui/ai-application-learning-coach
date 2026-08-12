# 推理服务与私有化部署

## 何时使用

用于比较 Ollama/vLLM、设计离线部署、客户现场安装和私有环境验收。

## 核心知识

<!-- UNIT:TRD-004 -->
### Ollama 与 vLLM 的部署定位（required）

Ollama 适合本地快速运行和开发体验，vLLM 面向高吞吐推理服务；具体支持模型、量化和硬件持续变化，选型时必须查当前官方文档。

执行步骤：

1. 先定义单机开发或生产服务目标
2. 在目标硬件安装锁定版本
3. 用同一任务压测吞吐、首字和显存
4. 验证 API、并发、监控和升级

掌握标准：能用压测和运维需求解释选型，并保留版本锁定与回滚。

版本敏感：是；使用前查当前官方文档。来源：[SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md), [SRC-117](https://raw.githubusercontent.com/ollama/ollama/main/README.md)。

<!-- UNIT:TRD-005 -->
### 私有化部署的完整边界（advanced）

私有化不只是模型放在内网，还包括模型与数据许可、身份权限、网络、密钥、日志、补丁、容量、备份和验收责任。

执行步骤：

1. 确认数据与模型许可
2. 设计网络区、鉴权和密钥管理
3. 建立离线安装与升级包
4. 压测并做故障恢复
5. 形成运维和验收手册

掌握标准：在断网或受限网络环境完成可重复部署、安全扫描、备份恢复和客户验收。

版本敏感：是；使用前查当前官方文档。来源：[SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md), [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md), [SRC-117](https://raw.githubusercontent.com/ollama/ollama/main/README.md)。

## 实践

- 在目标硬件上用同一模型分别验证本地开发和并发服务路径。
- 编制离线安装包、网络/权限图、升级回滚、备份恢复和验收手册。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 把本地能运行等同生产可用
- 不核验模型格式和硬件支持
- 离线部署后不更新漏洞
- 把远程遥测留在私有环境

## 来源

- [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md)（primary-or-community）
- [SRC-115](https://raw.githubusercontent.com/vllm-project/vllm/main/README.md)（primary-or-community）
- [SRC-117](https://raw.githubusercontent.com/ollama/ollama/main/README.md)（primary-or-community）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
