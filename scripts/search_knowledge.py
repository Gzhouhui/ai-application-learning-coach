"""Search the local verified knowledge catalog without network access."""

import argparse
import json
import re
from pathlib import Path


def score(unit, terms):
    text = " ".join([
        unit["id"], unit["domain"], unit["concept"], unit["explanation"],
        " ".join(unit["procedure"]), " ".join(unit["failure_modes"]),
    ]).lower()
    return sum(3 if term in unit["concept"].lower() else 1 for term in terms if term in text)


def main():
    parser = argparse.ArgumentParser(description="检索本 Skill 的核验知识单元")
    parser.add_argument("--query", required=True)
    parser.add_argument("--domain")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--knowledge-file", type=Path)
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 50:
        parser.error("limit must be between 1 and 50")
    default_file = Path(__file__).resolve().parents[1] / "data" / "knowledge_units.jsonl"
    path = args.knowledge_file or default_file
    units = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    terms = [t.lower() for t in re.findall(r"[\w\u4e00-\u9fff-]+", args.query) if t]
    ranked = []
    for unit in units:
        if args.domain and unit["domain"] != args.domain:
            continue
        value = score(unit, terms)
        if value:
            ranked.append((value, unit))
    ranked.sort(key=lambda item: (-item[0], item[1]["id"]))
    print(json.dumps({
        "query": args.query,
        "results": [dict(unit, score=value) for value, unit in ranked[:args.limit]],
        "notice": "version_sensitive=true 的结果在实施前核验当前官方文档。",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
