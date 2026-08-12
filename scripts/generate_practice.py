"""Generate acceptance-driven practice for a requested AI application topic."""

import argparse
import json


TEMPLATES = [
    ("基础", "解释并实现最小闭环", "实现可运行最小示例，保存输入、输出和至少 5 条测试。"),
    ("进阶", "优化并定位失败", "建立基线，改变一个变量，报告指标、失败样本和适用边界。"),
    ("面试", "系统设计与压力追问", "10 分钟画架构，回答选择、权限、评测、容量、故障和替代方案。"),
]


def main():
    parser = argparse.ArgumentParser(description="生成带验收和评分规则的练习")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--count", type=int, default=3)
    args = parser.parse_args()
    if args.count < 1 or args.count > 12:
        parser.error("count must be between 1 and 12")
    exercises = []
    for i in range(args.count):
        difficulty, action, acceptance = TEMPLATES[i % len(TEMPLATES)]
        exercises.append({
            "id": f"{args.topic.upper()}-{i+1:02d}",
            "difficulty": difficulty,
            "task": f"围绕 {args.topic}：{action}。",
            "acceptance": acceptance,
            "rubric": {"正确性": 35, "证据与测试": 30, "边界与失败": 20, "表达与复现": 15},
            "anti_cheat": "不能只贴框架截图或教程结果；必须说明本人决策与可复现证据。",
        })
    print(json.dumps({"topic": args.topic, "exercises": exercises}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
