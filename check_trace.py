"""Check the pilot and measure reverse coverage from StrictDoc's source index."""

import json
from pathlib import Path
import re
import subprocess

from strictdoc.core.project_config import ProjectConfigLoader
from strictdoc.core.traceability_index_builder import TraceabilityIndexBuilder
from strictdoc.helpers.parallelizer import NullParallelizer


DOCS = "/spec/requirements"
OUTPUT = "/out"
INPUTS = Path("/inputs")
MARKER_LINE = re.compile(r"\s*(?://|#|/\*|\*|<!--)\s*@relation\([^\r\n]*\)\s*(?:\*/|-->)?\s*")
SYSTEM = "RF-SYS-001"
SOFTWARE = "RF-SW-FLOOR-001"
TEST = "RF-SWT-FLOOR-001"


def require(condition, message):
    if not condition:
        raise SystemExit(f"Trace check failed: {message}")


def check_trace(index, components):
    for uid, kind in (
        (SYSTEM, "SYSTEM_REQUIREMENT"),
        (SOFTWARE, "SOFTWARE_REQUIREMENT"),
        (TEST, "SOFTWARE_TEST"),
    ):
        node = index.get_node_by_uid_weak2(uid)
        require(getattr(node, "node_type", None) == kind, f"expected {kind} {uid}")

    for child, parent, role in (
        (SOFTWARE, SYSTEM, "Refines"),
        (TEST, SOFTWARE, "Verifies"),
    ):
        parents = index.get_parent_relations_with_roles(index.get_node_by_uid(child))
        require(
            (parent, role) in {(node.reserved_uid, edge) for node, edge in parents},
            f"{child} must link to {parent} with role {role}",
        )

    if "FLOOR" not in components:
        return
    for path, uid, role, kind in (
        ("FLOOR/source/server.ts", SOFTWARE, "Implementation", "range"),
        ("FLOOR/tests/web-requests.test.mjs", TEST, "Test", "line"),
    ):
        coverage = index.get_coverage_info_weak(path)
        require(
            coverage is not None
            and any(
                marker.is_begin() and not marker.is_forward()
                and (marker.is_range_marker() if kind == "range" else marker.is_line_marker())
                and marker.role == role and uid in marker.reqs
                for marker in coverage.markers
            ),
            f"{path} is missing a {kind} marker for {uid} with role {role}",
        )
    print(f"Trace OK: {TEST} verifies {SOFTWARE}, which refines {SYSTEM}.")


def line_ranges(lines):
    """Represent physical line numbers as inclusive [start, end] pairs."""
    ranges = []
    for line in sorted(lines):
        if ranges and line == ranges[-1][1] + 1:
            ranges[-1][1] = line
        else:
            ranges.append([line, line])
    return ranges


def file_coverage(index, path, text):
    eligible = {
        number for number, line in enumerate(text.splitlines(), 1)
        if line.strip() and not MARKER_LINE.fullmatch(line)
    }
    linked = set()
    requirements = set()
    coverage = index.get_coverage_info_weak(path)
    for marker in coverage.markers if coverage is not None else ():
        if not marker.is_begin() or marker.is_forward() or marker.role != "Implementation":
            continue
        ids = {
            uid for uid in marker.reqs
            if getattr(index.get_node_by_uid_weak2(uid), "node_type", None) == "SOFTWARE_REQUIREMENT"
        }
        if not ids:
            continue
        if marker.is_range_marker():
            lines = range(marker.ng_range_line_begin + 1, marker.ng_range_line_end)
        elif marker.is_line_marker():
            lines = [marker.ng_source_line_begin + 1]
        else:
            continue
        counted = eligible.intersection(lines)
        if counted:
            linked.update(counted)
            requirements.update(ids)
    return {
        "eligible_lines": len(eligible),
        "linked_lines": len(linked),
        "linked_ranges": line_ranges(linked),
        "unmapped_ranges": line_ranges(eligible - linked),
        "requirements": sorted(requirements),
    }


def write_coverage(index, inventory):
    print(f"Coverage scope: {inventory['scope']} ({', '.join(inventory['components'])})")
    for key, component in inventory["components"].items():
        files = {}
        for path in component.pop("production_files"):
            relative = f"{key}/{path}"
            text = (INPUTS / "components" / relative).read_text(encoding="utf-8")
            files[path] = file_coverage(index, relative, text)
        total = sum(file["eligible_lines"] for file in files.values())
        linked = sum(file["linked_lines"] for file in files.values())
        unmapped_files = sum(file["linked_lines"] == 0 and file["eligible_lines"] > 0 for file in files.values())
        percent = 100 * linked / total if total else None
        component.update(files=files, eligible_lines=total, linked_lines=linked,
                         unmapped_lines=total - linked, unmapped_files=unmapped_files,
                         linked_percent=percent)
        summary = f"{percent:.3f}%" if percent is not None else "n/a"
        print(f"{key}: {linked}/{total} lines linked ({summary}); {unmapped_files} files with no links.")
    inventory["metric"] = "Nonblank physical lines, excluding standalone StrictDoc marker comments."
    (Path(OUTPUT) / "coverage.json").write_text(json.dumps(inventory, indent=2) + "\n")


if __name__ == "__main__":
    inventory = json.loads((INPUTS / "inventory.json").read_text())
    config = ProjectConfigLoader.load(DOCS, OUTPUT)
    index = TraceabilityIndexBuilder.create(
        project_config=config, parallelizer=NullParallelizer()
    )
    check_trace(index, inventory["components"])
    subprocess.run(
        [
            "strictdoc", "export", DOCS, "--output-dir", OUTPUT,
            "--formats", "html", "--no-parallelization",
        ],
        check=True,
    )
    write_coverage(index, inventory)
    print("Reports: out/html/index.html and out/coverage.json. Tests were not run.")
