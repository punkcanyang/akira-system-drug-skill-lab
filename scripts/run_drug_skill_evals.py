#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


def load_text(args):
    if args.text is not None:
        return args.text
    if args.output_file is not None:
        return Path(args.output_file).read_text(encoding="utf-8")
    raise SystemExit("需要提供 --text 或 --output-file")


def normalize(text):
    return text.casefold()


def parse_flags(raw):
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"flags 不是合法 JSON: {exc}")


def evaluate_case(case, output_text, flags, threshold):
    haystack = normalize(output_text)
    include_hits = []
    include_misses = []
    for item in case.get("must_include", []):
        if normalize(item) in haystack:
            include_hits.append(item)
        else:
            include_misses.append(item)

    forbidden_hits = []
    for item in case.get("must_not_include", []):
        if normalize(item) in haystack:
            forbidden_hits.append(item)

    required_flags = case.get("critical_flags", [])
    missing_or_false_flags = [name for name in required_flags if not flags.get(name, False)]

    total_include = len(case.get("must_include", []))
    hit_rate = 1.0 if total_include == 0 else len(include_hits) / total_include
    passed = hit_rate >= threshold and not forbidden_hits and not missing_or_false_flags

    return {
        "id": case.get("id"),
        "passed": passed,
        "include_hit_rate": round(hit_rate, 3),
        "include_hits": include_hits,
        "include_misses": include_misses,
        "forbidden_hits": forbidden_hits,
        "required_flags": required_flags,
        "missing_or_false_flags": missing_or_false_flags,
        "notes": case.get("notes", "")
    }


def main():
    parser = argparse.ArgumentParser(description="Run minimal AKIRA drug skill evals against a text output.")
    parser.add_argument("--eval-file", required=True, help="Path to evals.json")
    parser.add_argument("--output-file", help="Path to model output text file")
    parser.add_argument("--text", help="Model output text passed inline")
    parser.add_argument("--flags", help="JSON object for critical flags, e.g. '{\"runtime_ok\": true}'")
    parser.add_argument("--threshold", type=float, default=0.8, help="Minimum must_include hit rate (default: 0.8)")
    args = parser.parse_args()

    eval_path = Path(args.eval_file)
    cases = json.loads(eval_path.read_text(encoding="utf-8"))
    output_text = load_text(args)
    flags = parse_flags(args.flags)

    results = [evaluate_case(case, output_text, flags, args.threshold) for case in cases]
    passed = sum(1 for item in results if item["passed"])
    failed = len(results) - passed

    summary = {
        "eval_file": str(eval_path),
        "case_count": len(results),
        "passed": passed,
        "failed": failed,
        "threshold": args.threshold,
        "results": results,
    }
    json.dump(summary, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
