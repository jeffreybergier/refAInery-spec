# refAInery specification

The StrictDoc specification sits beside `refAInery-floor/`, the current
checkout for FLOOR (the factory floor).

## NOC system requirements

[`requirements/noc-system.sdoc`](requirements/noc-system.sdoc) specifies the
Network Operations Center: NOC owns the user-facing web and CLI service
endpoints and mediates all communication between modules. Every module uses
the same bidirectional internal protocol with NOC; non-NOC modules do not
communicate directly. FLOOR is the first integration. Test fixtures can verify
multi-module routing without introducing additional product modules.

The NOC document also owns the web UI, HTTP server/API, and CLI-facing system
requirements in the target architecture. Requirements moved from FLOOR retain
their IDs and links; evidence labeled **FLOOR baseline** refers to the current
standalone implementation, not to an assembled NOC deployment. Verify those
behaviors again through NOC as it is implemented. Browser-facing event streams
are separate from the internal module protocol.

NOC is now traced: [`requirements/noc-software.sdoc`](requirements/noc-software.sdoc)
clarifies existing NOC system obligations as software requirements
(`RF-SW-NOC-001`..`016` and `RF-SW-NOC-020`..`022`) and
[`requirements/noc-verification.sdoc`](requirements/noc-verification.sdoc)
records the executable evidence in `refAInery-noc/tests` as software tests
(`RF-SWT-NOC-001`..`019` and `RF-SWT-NOC-024`..`025`) and system tests
(`RF-SYST-020`..`028`, `RF-SYST-031`..`037`). Most NOC
tests drive a protocol-level FLOOR fixture rather than an assembled FLOOR, so
every NOC system-test record is labeled **partial** and says which clause it
does not reach. NOC production code carries inline `Implementation` markers
for every `RF-SW-NOC-*` requirement, and `RF-SWT-NOC-024` and `025` carry
`Test` markers in `tests/browser-detail.test.mjs`. A resolved link is not a
test result, and a linked requirement is not thereby verified; the toolbar
tests run against a DOM stub, so its pinned layout and 375 CSS pixel behavior
remain unverified in a real browser. Deployment topology and any
durable inter-module event replay contract remain open.

`RF-SYS-051` specifies resumable incremental sync for future client apps:
clients save independent cursors into one ordered feed of shared client-visible
state. This does not change the existing browser reconnect behavior
(`RF-SYS-019`). The exact sync data scope, cursor retention policy, transport,
and whether clients may queue writes while offline are not specified yet.

`RF-SYS-071` requires a personal access token (PAT) for all NOC client
interfaces, including browser, native app, and CLI access. Clients can have
independently revocable tokens, but all use the same single-user state. LAN,
Tailscale, and local access do not replace authentication. Standalone FLOOR's
historical no-login behavior is not part of the NOC target. This does not
apply to the intentionally public COMMS output on GitHub Pages.

## Planned modules

[`requirements/planned-modules.sdoc`](requirements/planned-modules.sdoc)
defines the scope of **MESS** (email and chat), **BUNK** (contacts, calendars,
and personal photos), **REC** (news, video, and other non-personal media), and
**COMMS** (public publishing via GitHub Pages). The NOC rule for inter-module
communication applies to all four.

[`requirements/mess-system.sdoc`](requirements/mess-system.sdoc) expands
`RF-SYS-052` into chat and email requirements. Like a ship's mess hall, MESS
is where conversations happen. The iMessage adapter uses `imsg` directly on
the Mac, without a myMessages dependency. The LINE adapter choice (ENIL or
another integration), cache budgets, and offline client writes are not fixed
by this draft. MESS Mail's initial browse and send contract is in
[`requirements/mess-mail.sdoc`](requirements/mess-mail.sdoc); the daily-use
search, reading, and triage requirements are in
[`requirements/mess-mail-daily.sdoc`](requirements/mess-mail-daily.sdoc).

[`requirements/bunk-system.sdoc`](requirements/bunk-system.sdoc) expands
`RF-SYS-077` into requirements for the private side of the ship: address books,
calendars, and a personal photo library. Contacts and calendars retain their
existing requirement IDs (`RF-SYS-068` and `RF-SYS-069`) and iCloud integration
paths. Photos attached to email or chat stay in MESS; they do not enter the
BUNK library automatically. No photo backend has been selected.

## FLOOR system requirements

[`requirements/floor-system.sdoc`](requirements/floor-system.sdoc) captures
the remaining FLOOR obligations, including queue and execution behavior,
recovery, and worker isolation. The original baseline was inferred from FLOOR
starting at `333d579` and extended during the reverse trace review.
Each record has a `VERIFICATION` field with a fixture, action, and pass/fail
checks, and an `EVIDENCE` field pointing to relevant FLOOR tests or identifying a
missing test. Test paths are relative to the FLOOR checkout. A component test
can support a requirement without verifying the assembled system. The evidence
notes are not StrictDoc trace links or test results.

Planned statistics requirements (`RF-SYS-055`–`058`) cover both managed and
unmanaged Pi sessions. FLOOR owns session and managed-run aggregates, including
per-agent harness counts. Unmanaged sessions also retain response-level usage
and provider, model, and tool breakdowns where recorded. The current transcript
usage display is not evidence that these aggregates are implemented.

[`requirements/floor-software.sdoc`](requirements/floor-software.sdoc) breaks
those behaviors into software obligations. Typed `Refines` links connect each
software requirement to its system parent or parents, including NOC-allocated
requirements that standalone FLOOR currently implements. In FLOOR, inline
`Implementation` markers connect each obligation to the relevant lines or
blocks; open the generated HTML to follow the links or inspect `coverage.json`
for the per-requirement inventory. The new implementation links do not imply
that the requirements have been verified.

[`requirements/floor-verification.sdoc`](requirements/floor-verification.sdoc)
contains the formal `Verifies` links for selected software and system
requirements. Each declared test has a `Test` marker beside its executable
assertions in FLOOR. Remaining evidence notes may still be partial or lack a
formal test record.

Use temporary state, synthetic Pi transcripts, and a loopback model fixture to
run the scenarios. The draft does not specify latency, throughput, or uptime
objectives: those need an agreed workload and measurable targets. The capacity
ceilings and timeout semantics already enforced by FLOOR are included.

## Viewer-only traceability pilot

`requirements/viewer-only.sdoc` retains the three pilot records unchanged. The
disabled HTTP dispatcher is a traceability example, not a supported operating
mode of the native service, which accepts submissions after successful startup.

| ID | What it traces |
| --- | --- |
| `RF-SYS-001` | Viewer-only mode must not start runs through submission. |
| `RF-SW-FLOOR-001` | The HTTP server must return 503 without dispatching when submission is disabled. It **refines** `RF-SYS-001`. The implementation comment is in `source/server.ts`. |
| `RF-SWT-FLOOR-001` | A Node test **verifies** `RF-SW-FLOOR-001`. Its source comment is in `tests/web-requests.test.mjs`. |

## Check the trace

From this repository:

```sh
./check
```

The launcher uses Python 3 and Git on the host. It runs StrictDoc from a host
install when one is on `PATH`, following the `strictdoc` command to its
interpreter so a pipx venv, a virtualenv and a system install all work:

```sh
pipx install strictdoc==0.30.1
```

Pin the version to match the `Containerfile`. The check imports StrictDoc
internals (`strictdoc.core.*`), which are not a stable API; 0.30.1 and 0.33.0
were both verified to produce identical `out/coverage.json`, but a different
release may not.

With no host install it falls back to the container, which is what the CI jobs
do — they build the image and set `CONTAINER_ENGINE`. To use it yourself:

```sh
podman build -f Containerfile -t refainery-spec:pilot .
./check
```

For Docker use `docker build` in the first command and
`CONTAINER_ENGINE=docker ./check` in the second. `./check` prints which of the
two it used.

`components.json` defines the stable component IDs, default checkout locations,
production roots, file extensions and test files to trace; it currently lists
FLOOR and NOC. By default `./check`
scans **all configured components** and fails if a checkout is missing. For an
explicitly scoped run or an alternate checkout:

```sh
./check --component FLOOR
./check --checkout FLOOR=/path/to/checkout
```

The launcher copies only in-scope Git-tracked files and the listed test files
into a temporary snapshot. It uses their working-tree contents, excluding
untracked files. The check publishes:

- `out/html/index.html`: StrictDoc requirements and clickable source traces.
  It includes source excerpts or files, so review before sharing it.
- `out/coverage.json`: per-requirement trace links, per-component and per-file
  counts, and linked and unmapped line ranges (inclusive, one-based). It records
  the run scope, each checkout's HEAD, dirty state and a digest of the scanned files.

## Read forward coverage

The denominator is all requirements in the spec, grouped by type. The software
counts show how many software requirements link to production code and how many
link to a verifying software test with a source marker. Only scanned components
can contribute source links. The system counts separately track software
refinements, declared system-test links, and links backed by a source marker
in the scanned test files. None of these counts measures test execution or
results.

## Read reverse coverage

FLOOR counts tracked `.ts`, `.js`, `.css` and `.html` files under `source/`,
including `source/public/`; NOC counts tracked `.js`, `.css` and `.html` files
under its `source/`. Tests and `.md` documentation are excluded from the
denominator. One eligible line is a nonblank physical line
other than a standalone StrictDoc marker comment; ordinary comments count.
This is a source-line estimate, not a count of executable statements.

A line is linked only when StrictDoc resolves an inline `Implementation`
marker to a software requirement: `scope=line` covers the following line,
and `scope=range_start` through `scope=range_end` covers the lines between them.
Overlapping markers count a line once. Files without any markers remain in the
denominator. There is no aggregate percentage across components and no minimum
coverage threshold. Use the unmapped ranges to find behavior that needs a
requirement, or implementation blocks that should link to an existing one.
Leave lines unmapped when a candidate requirement does not actually govern
that code; the metric is not a reason to attach whole-file links.

A missing pilot record, typed parent edge or in-scope source marker still fails
the trace check. A passing trace check means the links resolve; it does **not**
mean that any test ran. Until you rerun successfully, `out/` holds the last
successfully generated reports.

## Show coverage on GitHub pull requests

The **Requirements traceability / Reverse traceability** check shows forward
and reverse coverage on its check-run page and attaches a `trace-coverage` artifact with the
full `coverage.json`. It does not post a PR comment, upload the generated HTML,
or enforce a minimum percentage.

- **Spec PRs** check the proposed spec against FLOOR's public default branch.
- **FLOOR PRs** check the proposed code against the spec's public default branch.
  After publishing the spec, set the FLOOR repository Actions variable
  `REFAINERY_SPEC_REPOSITORY` to its `owner/repo` name. The FLOOR check is skipped
  until that variable is set.

Both workflows use GitHub's built-in read-only token for their own checkout and
read the other public repo anonymously. A private cross-repo checkout would
need separate read access and is not wired into these workflows. When adding
new IDs and their markers together, publish the spec IDs first: the spec check
can report zero implementation links for those IDs against older FLOOR code,
but new FLOOR markers need the IDs to exist in the spec's default branch.
Review full coverage after both repositories have the matching changes.

## Run the linked tests

From the FLOOR checkout, with Node 22.19 or newer and its dependencies
installed (`npm ci`):

```sh
npm test                                 # component and HTTP tests, including the pilot
npm run test:host                        # native Pi (any version) and a loopback model fixture
node --test tests/web-requests.test.mjs   # pilot and other HTTP intake cases
```

The host suite uses temporary state, a temporary Pi profile, and a fake
loopback provider. Its durability tests kill only fixture processes and
inject faults only into fixture databases. They do not use live credentials,
providers, state, or the running service. `./check` exports traceability; it
does not run tests or import their results.
