import argparse
import json
from pathlib import Path


def fill_results(tests: list[dict], results_by_id: dict) -> None:
    pending = list(tests)
    while pending:
        test = pending.pop()
        test_id = test["id"]
        if "value" in test and test_id in results_by_id:
            test["value"] = results_by_id[test_id]
        pending.extend(test.get("values", []))


def main() -> None:
    parser = argparse.ArgumentParser(description="Собрать отчёт по результатам тестов.")
    parser.add_argument("values", type=Path)
    parser.add_argument("tests", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()

    try:
        values = json.loads(args.values.read_text(encoding="utf-8-sig"))
        report = json.loads(args.tests.read_text(encoding="utf-8-sig"))
        results_by_id = {item["id"]: item["value"] for item in values["values"]}
        fill_results(report["tests"], results_by_id)
        report_json = json.dumps(report, ensure_ascii=False, indent=2)
        args.report.write_text(report_json + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Не удалось сформировать отчёт: {exc}\n")


if __name__ == "__main__":
    main()
