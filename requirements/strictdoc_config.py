from strictdoc.core.project_config import ProjectConfig, ProjectFeature


def create_config():
    return ProjectConfig(
        project_title="refAInery specification",
        project_features=[ProjectFeature.REQUIREMENT_TO_SOURCE_TRACEABILITY],
        source_root_path="/component",
        include_source_paths=["source/server.ts", "tests/web-requests.test.mjs"],
    )
