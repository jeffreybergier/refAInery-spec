"""Check the one pilot chain using StrictDoc's parsed graph and source index."""

import subprocess

from strictdoc.core.project_config import ProjectConfigLoader
from strictdoc.core.traceability_index_builder import TraceabilityIndexBuilder
from strictdoc.helpers.parallelizer import NullParallelizer


DOCS = "/spec/requirements"
OUTPUT = "/out"
SYSTEM = "RF-SYS-001"
SOFTWARE = "RF-SW-FLOOR-001"
TEST = "RF-SWT-FLOOR-001"


def require(condition, message):
    if not condition:
        raise SystemExit(f"Trace check failed: {message}")


def check_trace():
    config = ProjectConfigLoader.load(DOCS, OUTPUT)
    index = TraceabilityIndexBuilder.create(
        project_config=config, parallelizer=NullParallelizer()
    )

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

    for path, uid, role in (
        ("source/server.ts", SOFTWARE, "Implementation"),
        ("tests/web-requests.test.mjs", TEST, "Test"),
    ):
        coverage = index.get_coverage_info_weak(path)
        require(
            coverage is not None
            and any(
                marker.is_line_marker() and marker.role == role and uid in marker.reqs
                for marker in coverage.markers
            ),
            f"{path} is missing a line marker for {uid} with role {role}",
        )


if __name__ == "__main__":
    check_trace()
    subprocess.run(
        [
            "strictdoc", "export", DOCS, "--output-dir", OUTPUT,
            "--formats", "html", "--no-parallelization",
        ],
        check=True,
    )
    print(f"Trace OK: {TEST} verifies {SOFTWARE}, which refines {SYSTEM}.")
    print("Implementation and software-test source links resolved. Tests were not run.")
