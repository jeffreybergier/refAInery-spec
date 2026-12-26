"""Render both traceability directions as a GitHub Actions job summary."""

import argparse
import json
from pathlib import Path


def markdown(report):
    scope = {"all_configured": "all configured components", "selected": "selected components"}
    lines = [
        "## Forward requirements coverage",
        "",
        f"Source scope: {scope[report['scope']]}. Totals include all requirements in the spec.",
        "These counts show links, not whether any test passed.",
        "",
        "| Trace | Requirements linked | Coverage |",
        "| --- | ---: | ---: |",
    ]
    for key, label in (
        ("software_implementation", "Software requirements → implementation"),
        ("software_test", "Software requirements → software test source"),
        ("system_refinement", "System requirements → software refinements"),
        ("system_test", "System requirements → declared system tests"),
        ("system_test_source", "System requirements → system test source"),
    ):
        counts = report["forward"]["counts"].get(key)
        if counts is None:  # Older artifacts did not include system test source.
            continue
        linked, total = counts["linked"], counts["total"]
        rate = f"{linked / total:.1%}" if total else "n/a"
        lines.append(f"| {label} | {linked:,}/{total:,} | {rate} |")

    lines += [
        "",
        "## Reverse requirements coverage",
        "",
        "| Component | Linked lines | Eligible lines | Linked | Unmapped files | Scanned HEAD |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for key, component in report["components"].items():
        percent = component["linked_percent"]
        rate = f"{percent:.3f}%" if percent is not None else "n/a"
        head = component["head"][:12] if component["head"] else "unversioned"
        dirty = " (dirty)" if component["dirty"] else ""
        lines.append(
            f"| {key} | {component['linked_lines']:,} | {component['eligible_lines']:,} | "
            f"{rate} | {component['unmapped_files']:,} | `{head}`{dirty} |"
        )
    lines += ["", "Download `trace-coverage` for per-requirement links, per-file counts, and unmapped ranges."]
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    print(markdown(json.loads(args.report.read_text(encoding="utf-8"))))
