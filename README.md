# refAInery SPEC

The StrictDoc specification sits beside `refAInery-floor/`, the current
checkout for FLOOR (the factory floor).

## HELM application UI

**Proposed for review: managed FLOOR Statistics.** This revises Stats access in the approved transcript design below. Review [lead-only access and All Agents scope](requirements/helm-system.sdoc) (RF-SYS-HELM-004/005), [title](requirements/helm-navigation.sdoc), [content, shared tabs and number formatting](requirements/helm-software.sdoc) (010, 021, 023, 024, 037–038) and [acceptance scenarios](requirements/helm-verification.sdoc) (RF-SYST-HELM-009, RF-SWT-HELM-013/014/037/038). No change to ordinary Pi or FLOOR data APIs.

**Approved: managed FLOOR transcripts.** [HELM behavior](requirements/helm-system.sdoc) (RF-SYS-HELM-003/004 and RF-SYS-090), [controls and links](requirements/helm-software.sdoc) (018, 021–023, 025, 036) and [FLOOR authority](requirements/floor-software.sdoc) (023, 197). Review the [HELM](requirements/helm-verification.sdoc) and [FLOOR](requirements/floor-verification.sdoc) scenarios as acceptance criteria, not evidence of implementation.

**Proposed for review:** [Synchronization and local notifications](requirements/notification-capability-map.md).
Start with the proposed defaults and platform parity exceptions. The linked
system requirements and verification scenarios are not approval or test evidence.

**Approved:** [Image synchronization and display](requirements/helm-images.sdoc)
(RF-SYS-HELM-IMG-001–010). The UI promotes the same work that background
sync schedules. See the [software refinements](requirements/helm-image-software.sdoc).
Approval and trace links do not establish platform verification.

**Approved:** [Navigation titles and content availability](requirements/helm-navigation.sdoc)
(RF-SYS-HELM-NAV-001–006). Corresponding presentation requirements are recorded
in RF-SW-HELM-001/008/010, RF-SYS-BUNK-SYNC-004, RF-SW-BUNK-UI,
RF-SYST-BUNK-SYNC-004, RF-SYS-HELM-MEDIA-005, RF-SW-MEDIA-HELM-002/005
and RF-SW-REC-008. Approval does not establish platform verification.

The [Markdown reading capability map](requirements/document-capability-map.md) links
the common body format, HELM reader and module conversion requirements. The [wire
and storage contract](requirements/document-wire-v1.md), [software refinements](requirements/document-software.sdoc)
and [synthetic fixtures](fixtures/document-read/README.md) are the shared handoff.
The [system acceptance cases](requirements/document-acceptance.sdoc) and [software
checks](requirements/document-verification.sdoc) trace 39 chains: 38 document
requirements and the revised Mail cutover. The [trace audit](requirements/document-trace-audit.md)
distinguishes source links, partial executable evidence and unverified behavior.

[`requirements/helm-system.sdoc`](requirements/helm-system.sdoc) and
[`requirements/helm-software.sdoc`](requirements/helm-software.sdoc) describe
the application UI for the browser and native clients. Layout, navigation, drafts,
status and error presentation, and client-side reconciliation belong to HELM.
NOC remains the API, CLI and module hub, and serves the browser bootstrap and
HELM distribution. FLOOR and MESS remain authoritative for their data and
operations.

`RF-SYS-033`, `041`, and `090`–`092` retain their IDs under HELM.
Standalone FLOOR browser tests are evidence for that implementation only,
not for the NOC-hosted HELM client.

[HELM verification](requirements/helm-verification.sdoc) links paired system and software tests to `source/tests/system/scenarios.mjs` in HELM. See `docs/SYSTEM-TESTS.md` there for the isolated Chromium run and per-case evidence. These are partial tests: a resolved link is not a passing result and WASM cannot verify iOS parity.

HELM is served directly at `/`, with fragment navigation and no legacy
application paths, redirects or fallback. Outstanding workflow and platform
verification belongs to HELM.

[HELM chat receipts](requirements/helm-chat-receipts.sdoc) distinguish the
operator's Seen position from Matrix readers and confirmed FLOOR instructions.
The focused browser cases are in `source/tests/system/smoke.test.mjs` and
`source/tests/system/floor-operator.test.mjs`. The iOS `noc-sync-test` fixture
checks cached positions, not visual parity.

## NOC system requirements

[`requirements/noc-system.sdoc`](requirements/noc-system.sdoc) specifies the
Network Operations Center: NOC owns the user-facing web and CLI service
endpoints and mediates all communication between modules. Every module uses
the same bidirectional internal protocol with NOC; non-NOC modules do not
communicate directly. FLOOR is the first integration. Test fixtures can verify
multi-module routing without introducing additional product modules.

The NOC document owns HTTP hosting and API and CLI-facing system requirements,
not application presentation. This includes authentication, request integrity,
asset caching, API projections and redaction, routing, availability, and ordered
feeds. Requirements moved from FLOOR retain their IDs and links; **FLOOR
baseline** evidence refers to the standalone implementation, not to an
assembled NOC deployment. Client-facing event streams are separate from the
internal module protocol.

[`requirements/noc-software.sdoc`](requirements/noc-software.sdoc) refines
NOC's service obligations, and
[`requirements/noc-verification.sdoc`](requirements/noc-verification.sdoc)
records evidence from `refAInery-noc/tests`. Most NOC tests drive a
protocol-level FLOOR fixture rather than an assembled FLOOR, so the NOC
verification records document the limits of their evidence. Existing
inline `Implementation` and `Test` markers keep tracing those implementations
and tests. A resolved link is not evidence of a passing test.

`RF-SYS-051` specifies NOC's resumable incremental feed, and `RF-SW-HELM-001`
specifies how HELM commits its projection and independent cursor. The exact
sync data scope, cursor retention policy, and whether clients may queue new
writes while offline are not specified here.

`RF-SYS-071` requires personal access token (PAT) authentication for NOC
client interfaces, including the Unix-socket CLI, except on the dedicated
`127.0.0.1` HTTP listener defined by `RF-SYS-072`. Valid PATs are independently
revocable and grant the same reads and mutations on the same single-user state,
with no roles or per-token permissions. The dedicated listener permits the same
operations without a PAT but retains Host, Origin and request-integrity checks.
LAN, Tailscale and loopback access to a protected listener do not replace
authentication. This policy does not apply to the intentionally public COMMS
output on GitHub Pages.

## Planned modules

[`requirements/planned-modules.sdoc`](requirements/planned-modules.sdoc)
defines the scope of **MESS** (email and chat), **BUNK** (contacts, calendars,
and personal photos), **REC** (news, video, and other non-personal media), and
**COMMS** (public publishing via GitHub Pages). The NOC rule for inter-module
communication applies to all four.

The [REC capability map](requirements/rec-capability-map.md),
[RSS/Atom requirements](requirements/rec-rss.sdoc),
[REC, NOC and HELM podcast requirements](requirements/rec-podcasts.sdoc) and
[verification cases](requirements/rec-verification.sdoc) refine the news and audio portions of
`RF-SYS-053`. REC owns ingestion and shared read state. HELM uses its existing
sync worker, credential-scoped store and durable outbox through NOC. The [REC
trace audit](requirements/rec-trace-audit.md) maps source evidence to the cases,
lists test commands and separates software checks from platform acceptance.

The [YouTube and media capability map](requirements/media-capability-map.md)
refines the video portion of `RF-SYS-053`. The [catalog](requirements/rec-youtube.sdoc),
[REC library and viewing state](requirements/rec-media.sdoc),
[NOC transfers](requirements/noc-media.sdoc) and [HELM downloads and playback](requirements/helm-media.sdoc)
are planned system requirements, not implementation or passing test evidence.

The [media wire contract](requirements/media-wire.md) defines REC, NOC and
HELM interoperability. The capability map links the corresponding software,
component test and system acceptance records. Run the scoped trace check from
the media integration spec checkout:

```sh
./check --component REC --component NOC --component HELM
```

Use isolated REC and NOC state, synthetic provider metadata and credentials,
and redistributable media fixtures for the planned acceptance checks. The
HELM parity gate (`RF-SYST-MEDIA-HELM-000`) requires separate platform results;
trace validation and Chromium results alone do not satisfy it.

[`requirements/mess-system.sdoc`](requirements/mess-system.sdoc) expands
`RF-SYS-052` into chat and email requirements. Like a ship's mess hall, MESS
is where conversations happen. The iMessage adapter uses `imsg` directly on
the Mac, without a myMessages dependency. The LINE adapter choice (ENIL or
another integration), cache budgets, and offline client writes are not fixed
by this draft. MESS Mail's initial browse and send contract is in
[`requirements/mess-mail.sdoc`](requirements/mess-mail.sdoc); the daily-use
search, reading, and triage requirements are in
[`requirements/mess-mail-daily.sdoc`](requirements/mess-mail-daily.sdoc).

[Matrix image sending, Phase 1](requirements/mess-matrix-image-send.sdoc)
covers sending one local JPEG, PNG or HEIC file from a CLI through NOC and
MESS. It extends [text sending](requirements/mess-matrix-send.sdoc) without
changing [owned artwork delivery](requirements/mess-matrix-artwork.sdoc).
Run `node --test tests/mess-image.system.mjs` from the sibling NOC checkout
for the CLI and service acceptance case with an isolated Matrix server.
Live bridge verification remains separate.

[HELM photo composition, Phase 2](requirements/helm-mess-image-compose.sdoc)
keeps Read on the left and groups Photo and Stamps next to Send. Native
pickers feed private drafts and the durable Phase 1 outbox. The
[six composer mockups](requirements/helm-mess-image-compose.svg) show the
320-point layout in both themes. They are not platform acceptance evidence.

![HELM MESS photo controls](requirements/helm-mess-image-compose.svg)

[`requirements/bunk-system.sdoc`](requirements/bunk-system.sdoc) expands
`RF-SYS-077` into requirements for the private side of the ship: address books,
calendars, and a personal photo library. Contacts and calendars retain their
existing requirement IDs (`RF-SYS-068` and `RF-SYS-069`) and iCloud integration
paths. Photos attached to email or chat stay in MESS; they do not enter the
BUNK library automatically. No photo backend has been selected.

The [BUNK V1 capability map](requirements/bunk-capability-map.md) indexes the
read-only HELM release: a two-entry menu, complete contact replication and a
rolling calendar replica. Search, writes and photos remain outside V1.
The [BUNK trace audit](requirements/bunk-trace-audit.md) separates source links,
recorded host and target fixture results, and remaining acceptance gaps.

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
requirements. Implemented tests have a `Test` marker beside their executable assertions in
FLOOR. Planned cases describe acceptance criteria, not passing results.
Remaining evidence notes may still be partial or lack a formal test record.

Use temporary state, synthetic Pi transcripts, and a loopback model fixture to
run the scenarios. The draft does not specify latency, throughput, or uptime
objectives: those need an agreed workload and measurable targets. The capacity
ceilings and timeout semantics already enforced by FLOOR are included.

### FLOOR history retention

`RF-SYS-093`–`094` and `RF-SYS-HELM-006` define a 20-day inactivity
threshold followed by a 10-day warning. The warning starts when FLOOR
**observes** inactivity, not when the history first qualified. A shutdown
counts toward an existing warning but cannot create one. A newer Pi write
clears the mark before any deletion decision, even after a long shutdown.

| Capability | StrictDoc refinements | Depends on |
| --- | --- | --- |
| `history-retention` | [FLOOR 201–202](requirements/floor-software.sdoc): activity and nullable `expiringSince` | — |
| `history-expiration` | [FLOOR 203](requirements/floor-software.sdoc), [NOC 031](requirements/noc-software.sdoc), [HELM 025](requirements/helm-software.sdoc): warnings and Keep Forever | `history-retention` |
| `history-purge` | [FLOOR 204–205](requirements/floor-software.sdoc): safe removal of the entire unit | `history-retention` |
| `history-replication` | [NOC 031](requirements/noc-software.sdoc), [HELM 026](requirements/helm-software.sdoc): live and offline reconciliation | `history-purge` |
| `history-reclamation` | FLOOR 205 and HELM 026: release storage for reuse | `history-purge`, `history-replication` |

Executable coverage includes [FLOOR](requirements/floor-verification.sdoc)
`tests/history-retention.test.mjs` (including crash recovery) and headless hub tests,
[NOC](requirements/noc-verification.sdoc) session operation and replay tests, and
[HELM](requirements/helm-verification.sdoc) shared C backfill and connected WASM
operator tests. The full simultaneous iOS/WASM journey in RF-SYST-HELM-010
remains an acceptance scenario; running either target alone does not prove it.
Use only temporary state and synthetic transcripts. No live history is a test fixture.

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
production roots, file extensions and test files to trace. The component repos
are independent sibling checkouts; their parent needs no Git repo or submodules.
By default `./check`
scans **all configured components** and fails if a checkout is missing. For an
explicitly scoped run or an alternate checkout:

```sh
./check --component FLOOR
./check --checkout FLOOR=/path/to/checkout
```

The launcher copies the working-tree contents of in-scope Git-tracked files,
including tracked tests, into a temporary snapshot. Document reading requires sibling
revisions containing the corresponding registered tests. HELM stages first-party C
(including `.inc` files), Objective-C and web adapters from its platform and shared
production roots, keeps tests explicit, and excludes vendored dependencies.
The `INTEGRATION` component opts into `unversioned_tests` for the explicitly registered umbrella tests in
`../scripts/`. From the umbrella, run `scripts/test-all.mjs --with-spec --with-host`
or `node --test scripts/test-document-read.mjs scripts/test-mess-send.mjs` for
just the assembled NOC/producer acceptance slices. Those slices don't run HELM.
This mode stages only explicitly named regular files, never scans the directory,
and rejects production roots, missing tests, symlinks and paths outside it.
The check publishes:

- `out/html/index.html`: StrictDoc requirements and clickable source traces.
  It includes source excerpts or files, so review before sharing it.
- `out/coverage.json`: per-requirement trace links, per-component and per-file
  counts, and linked and unmapped line ranges (inclusive, one-based). It records
  the run scope and a digest of each component's staged files. `head` and `dirty`
  report Git state for checkouts and are `null` for unversioned tests.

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
new IDs and their markers together, publish the spec IDs first if the staged
file inventory is unchanged. The document-reading inventory also expects new
tracked FLOOR tests, while new FLOOR markers expect the spec IDs, so the
independent default-branch checks require a coordinated rollout. Use matching
isolated checkouts to verify the pair first.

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
