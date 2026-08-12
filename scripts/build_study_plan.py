"""Generate a bounded daily AI application learning plan as JSON."""

import argparse
import json


SEVEN = [
    ("模型 API 与工程骨架", ["结构化需求抽取 API", "20 条基线评测"], ["schema 异常有测试", "记录质量/延迟/成本"]),
    ("企业知识库摄取与检索", ["可追溯 RAG 基线", "召回报告"], ["文档版本/权限/定位齐全", "Recall@k 可复现"]),
    ("RAG 优化与评测", ["混合检索与 rerank", "引用和拒答", "分层评测报告"], ["引用支持结论", "能定位失败层"]),
    ("受限 Agent/Workflow", ["工具契约和状态图", "Agent 压力测试"], ["幂等/审批/预算/停止有测试"]),
    ("全栈集成与部署", ["Spring Boot/FastAPI 或 Node/FastAPI 联调", "Docker/Nginx 部署"], ["trace 贯通", "超时/断连/回滚已演练"]),
    ("私有化与客户交付", ["私有化部署方案", "POC 方案", "项目验收与培训清单"], ["不伪造硬件结果", "每个验收项有证据"]),
    ("作品集和面试", ["项目 README 与演示", "简历要点", "面试错题本"], ["两分钟讲项目", "十分钟画系统", "五分钟分层排障"]),
]


def main():
    parser = argparse.ArgumentParser(description="生成 AI 应用/FDE 学习计划")
    parser.add_argument("--days", type=int, required=True)
    parser.add_argument("--hours-per-day", type=float, required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--background", default="未提供")
    args = parser.parse_args()
    if args.days < 1 or args.days > 90:
        parser.error("days must be between 1 and 90")
    if args.hours_per_day <= 0 or args.hours_per_day > 12:
        parser.error("hours-per-day must be between 0 and 12")

    days = []
    for index in range(args.days):
        title, deliverables, acceptance = SEVEN[min(index * 7 // args.days, 6)]
        hours = args.hours_per_day
        learn = round(hours * 0.25, 2)
        build = round(hours * 0.42, 2)
        evaluate = round(hours * 0.21, 2)
        interview = round(hours - learn - build - evaluate, 2)
        days.append({
            "day": index + 1,
            "theme": title,
            "hours": hours,
            "blocks": {"学习": learn, "实现": build, "评测与文档": evaluate, "面试表达": interview},
            "deliverables": deliverables,
            "acceptance": acceptance,
        })
    print(json.dumps({
        "target": args.target, "background": args.background,
        "days": days, "total_hours": args.days * args.hours_per_day,
        "rule": "每天必须产生代码、测试、指标或文档证据；当前技术在使用时核验官方文档。",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
