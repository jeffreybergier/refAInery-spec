import os

from strictdoc.core.project_config import ProjectConfig, ProjectFeature


def create_config():
    return ProjectConfig(
        project_title="refAInery specification",
        project_features=[ProjectFeature.REQUIREMENT_TO_SOURCE_TRACEABILITY],
        # The Containerfile binds the staged sources here. "check" points this at
        # its own staging directory when StrictDoc runs on the host.
        source_root_path=os.environ.get("SPEC_SOURCES", "/inputs/components"),
    )