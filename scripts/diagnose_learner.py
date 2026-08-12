"""Diagnose an AI-application learner profile and return a deterministic JSON path."""

import argparse
import json


def main():
    parser = argparse.ArgumentParser(description="诊断 AI 应用/FDE 学习者的优势与优先缺口")
    parser.add_argument("--profile-json", required=True, help="UTF-8 JSON object")
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile_json)
    except json.JSONDecodeError as exc:
        parser.error(f"profile-json is invalid JSON: {exc}")

    languages = {str(x).lower() for x in profile.get("languages", [])}
    skills = {str(x).lower() for x in profile.get("skills", [])}
    ai = {str(x).lower() for x in profile.get("ai_skills", [])}
    target = str(profile.get("target_role", "AI应用工程师"))
    strengths = []
    if "java" in languages and any("spring" in skill for skill in skills):
        strengths.append("Java/Spring Boot 后端")
    if "python" in languages:
        strengths.append("Python 开发")
    if skills & {"mysql", "postgresql", "oracle", "redis"}:
        strengths.append("数据存储")
    if "docker" in skills:
        strengths.append("容器化基础")
    if ai & {"prompt", "prompt engineering"}:
        strengths.append("Prompt 基础")

    gaps = []
    if not any("rag" in item or "知识库" in item for item in ai):
        gaps.append("RAG 企业知识库：解析、分块、检索、引用与评测")
    if not any("agent" in item or "workflow" in item for item in ai):
        gaps.append("Agent/Workflow：工具契约、状态、权限、审批与兜底")
    if "docker" not in skills or not any(x in skills for x in {"nginx", "linux"}):
        gaps.append("工程部署：Docker、Nginx、日志、压测与故障恢复")
    if "fde" in target.lower() or "实施" in target or "售前" in target:
        gaps.append("客户交付：需求发现、POC、演示、项目验收与培训")

    result = {
        "target_role": target,
        "strengths": strengths or ["尚未提供可验证工程优势"],
        "priority_gaps": gaps,
        "recommended_path": [
            {"domain": "foundations", "goal": "模型 API 与结构化输出可测试"},
            {"domain": "rag", "goal": "企业知识库有召回、引用与评测证据"},
            {"domain": "agents", "goal": "受限工具调用与失败兜底"},
            {"domain": "engineering", "goal": "全栈集成和可重复部署"},
            {"domain": "projects", "goal": "POC、验收、培训与面试表达"},
        ],
        "honesty_boundary": "诊断只基于自报信息；用代码、测试、指标或交付材料复核每项能力。",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
