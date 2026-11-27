# refAInery specification

A one-chain StrictDoc pilot for viewer-only submission. This repo sits beside
`refAInery/`, the current checkout for FLOOR (the factory floor). `requirements/viewer-only.sdoc` holds the
three pilot records:

| ID | What it traces |
| --- | --- |
| `RF-SYS-001` | Viewer-only mode must not start runs through submission. |
| `RF-SW-FLOOR-001` | The HTTP server must return 503 without dispatching when submission is disabled. It **refines** `RF-SYS-001`. The implementation comment is in `source/server.ts`. |
| `RF-SWT-FLOOR-001` | A Node test **verifies** `RF-SW-FLOOR-001`. Its source comment is in `tests/web-requests.test.mjs`. |

## Check the trace

From this repository:

```sh
podman build -f Containerfile -t refainery-spec:pilot .
./check
```

For Docker, use `docker build` in the first command and
`CONTAINER_ENGINE=docker ./check` in the second. To use a different FLOOR
checkout, pass its path as the first argument to `./check`.

The check runs StrictDoc offline. It mounts just the requirements, checker and
two FLOOR files read-only, and writes the HTML report to
`out/html/index.html`. Open the pilot document's traceability view to follow the
requirement links; the implementation and test links open annotated source
pages. The report includes the two source files, so keep it local unless you
intend to share them.

The check fails if a pilot record, typed parent edge or inline source marker is
missing. A successful trace check means the links resolve; it does **not** mean
that any test ran. Treat the HTML as the last generated report, not as proof
that a later failing check passed.

## Run the software test

Using the locally built `refainery-app:local` image, run from the FLOOR
checkout:

```sh
podman run --rm --network none \
  -v "$PWD/source:/app/source:ro" -v "$PWD/tests:/app/tests:ro" \
  refainery-app:local node --test tests/web-requests.test.mjs
```

This exercises the server with disposable fixtures and does not boot the
full Compose service or use SDK archives, credentials or live storage. Look for
`RF-SWT-FLOOR-001` in the test results. System verification, test-evidence import,
conflict rules and requirements backfill are intentionally deferred.
