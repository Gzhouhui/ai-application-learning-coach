# 企业知识库与 Agent 平台项目蓝图

## 何时使用

用于作品集、企业知识库、智能助手、Agent 平台和可复用行业方案设计。

## 核心知识

<!-- UNIT:PRJ-003 -->
### 企业知识库项目蓝图（required）

企业知识库项目同时是数据治理、检索工程、权限集成和业务采纳项目；核心交付不是聊天页面，而是可信、可更新、可追溯的知识服务。

执行步骤：

1. 选定高价值问题与知识范围
2. 盘点格式、权限和更新责任
3. 建设摄取检索引用评测链路
4. 接入身份与现有系统
5. 试点后用失败数据迭代

掌握标准：关键问题命中率、引用正确率、权限、更新 SLA 和用户采纳达到门槛。

版本敏感：是；使用前查当前官方文档。来源：[SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md), [SRC-081](https://raw.githubusercontent.com/netease-youdao/QAnything/master/README.md), [SRC-103](https://docs.dify.ai/zh/home)。

<!-- UNIT:PRJ-004 -->
### 智能助手与 Agent 平台项目（advanced）

Agent 平台需要统一模型、工具、身份、审批、状态、评测和追踪，同时允许业务流程以受控方式扩展。

执行步骤：

1. 从一个高价值受限流程起步
2. 定义工具注册和权限模型
3. 实现轨迹、预算、审批与评测
4. 建立版本发布和复用机制

掌握标准：新增场景可复用平台能力而不绕过治理，关键动作全程可审计。

版本敏感：是；使用前查当前官方文档。来源：[SRC-085](https://docs.langchain.com/oss/python/langchain/overview), [SRC-093](https://developers.llamaindex.ai/python/framework/), [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md)。

## 实践

- 按需求、数据、身份、离线摄取、在线问答、评测、观测和交付画完整架构。
- 为项目写 README、架构决策、接口说明、部署步骤、演示脚本和已知限制。

## 验收

- 能脱离教程解释选择、替代方案与适用边界。
- 实践产物有自动测试、代表样本、指标或客户验收证据。
- 失败时能按层定位，并把失败样本加入回归集。

## 失败模式

- 一次性导入所有文件
- 不指定知识维护责任人
- 先建通用平台再找场景
- 每个团队自行保存密钥

## 来源

- [SRC-079](https://raw.githubusercontent.com/infiniflow/ragflow/main/README.md)（primary-or-community）
- [SRC-081](https://raw.githubusercontent.com/netease-youdao/QAnything/master/README.md)（primary-or-community）
- [SRC-085](https://docs.langchain.com/oss/python/langchain/overview)（primary）
- [SRC-093](https://developers.llamaindex.ai/python/framework/)（primary）
- [SRC-100](https://raw.githubusercontent.com/langgenius/dify/main/README.md)（primary-or-community）
- [SRC-103](https://docs.dify.ai/zh/home)（primary）
- 技术事实核验日期：2026-08-12；版本敏感内容在实际使用时重新核验。
