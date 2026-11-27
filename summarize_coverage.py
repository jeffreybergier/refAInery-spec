"""Render the reverse traceability report as a GitHub Actions job summary."""

import argparse
import json
from pathlib import Path


def markdown(report):
    scope = {"all_configured": "all configured components", "selected": "selected components"}
    lines = [
        "## Reverse requirements coverage",
        "",
        f"Scope: {scope[report['scope']]}. This measures code-to-requirement links, not test execution.",
        "",
        "| Component | Linked lines | Eligible lines | Linked | Unmapped files | Scanned HEAD |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for key, component in report["components"].items():
        percent = component["linked_percent"]
        rate = f"{percent:.3f}%" if percent is not None else "n/a"
        dirty = " (dirty)" if component["dirty"] else ""
        lines.append(
            f"| {key} | {component['linked_lines']:,} | {component['eligible_lines']:,} | "
            f"{rate} | {component['unmapped_files']:,} | `{component['head'][:12]}`{dirty} |"
        )
    lines += ["", "Download the `trace-coverage` artifact for per-file counts and unmapped ranges."]
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    print(markdown(json.loads(args.report.read_text(encoding="utf-8"))))
