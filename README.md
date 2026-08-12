# AI Application Learning Coach / AI 应用学习教练

一个面向 AI 应用工程师与 FDE 的 Codex Skill，帮助用户学习、实践和面试以下主题：

- LLM API、Prompt 与 Context Engineering
- 企业知识库、RAG、评估、引用与排错
- Workflow、Agent、工具调用、状态、记忆与兜底
- Spring Boot、FastAPI、数据库、缓存、Docker 与生产运维
- 微调决策、推理服务和私有化部署
- 售前 POC、客户演示、试点、验收、培训与客户成功

## 安装

将仓库克隆或复制到 Codex Skills 目录，并确保最终目录名为：

```text
ai-application-learning-coach
```

示例目录：

```text
~/.codex/skills/ai-application-learning-coach/
```

重启 Codex 或新建任务后，可显式调用：

```text
$ai-application-learning-coach
```

也可以直接运行离线脚本：

```bash
python scripts/diagnose_learner.py --help
python scripts/build_study_plan.py --help
python scripts/generate_practice.py --help
python scripts/search_knowledge.py --help
```

脚本只使用 Python 标准库，不上传学习档案，也不主动访问网络。

## 快速开始

可以向 Skill 提出：

- “我是 Java 后端，给我制定每天 6 小时的一周 FDE 学习计划。”
- “教我构建带引用和权限隔离的企业 RAG，并给出验收标准。”
- “模拟 Agent 系统设计面试，逐题追问并评分。”
- “帮我准备售前 POC、客户演示、试点上线和项目验收材料。”

## 目录

```text
SKILL.md                 Skill 的入口和行为协议
agents/                  Codex 显示与默认提示配置
references/              分主题学习、项目和面试参考
data/                    结构化知识单元
evals/                   行为评估场景与预期
scripts/                 离线诊断、计划、练习和检索工具
SOURCES.md               精选公开来源
NOTICE.md                第三方内容与版本边界
```

## 诚实边界

- 一周计划旨在建立可运行、可测试、可解释、可面试的最小能力闭环，不代表一周精通全部 AI 技术。
- 项目、客户、生产规模、准确率、性能、收益和个人贡献必须由使用者自己的证据支持。
- 模型、API、框架、许可证和部署支持会变化；实施前应核验当前官方文档。
- 本仓库不包含原始课程文档、网页全文、视频、字幕、逐字稿或受限分享链接。

## 权利与贡献

本仓库原创代码与文档采用 [MIT License](LICENSE)。第三方名称、商标、文档、仓库、论文及链接资源不因此转为 MIT 许可，具体边界见 [NOTICE.md](NOTICE.md) 和 [SOURCES.md](SOURCES.md)。欢迎按 [CONTRIBUTING.md](CONTRIBUTING.md) 提交可验证、可追溯且不侵犯第三方权利的改进。
