# Document Read v1 trace audit

Candidate siblings: FLOOR `000944d`, HELM `doc-read` with `HELM-UI-001`, MESS `cd478a7`, NOC `7d2c682`, REC `c612ed6`, this SPEC revision, and the explicitly registered `doc-read/scripts/` acceptance sources. The full six-component StrictDoc export resolves. Counts below are **source links**, not test results or full acceptance.

## All 39 chains

The denominator pairs each record in [system acceptance](document-acceptance.sdoc) with its `Verifies` parent and the corresponding refinement and test in [software verification](document-verification.sdoc). The revised Mail chain is `RF-SYS-MAIL-001` → `RF-SW-MAIL-DOC-001`, with its system and software `*-TEST-MAIL-DOC-001` records. Its software check also verifies changed portions of `RF-SW-MAIL-005` and `RF-SW-HELM-006`; legacy Mail refinements and tests do not add chains or substitute for the cutover test.

| Scope | Chains | Software refinement with implementation source | Software verification with test source | System acceptance with test source |
|---|---:|---:|---:|---:|
| Shared document | 9 | 9 | 9 | 9 |
| HELM | 13 | 13 | 13 | 13 |
| MESS | 7 | 7 | 7 | 7 |
| REC | 4 | 4 | 4 | 4 |
| FLOOR | 5 | 5 | 5 | 5 |
| Revised Mail | 1 | 1 | 1 | 1 |
| **Total** | **39** | **39** | **39** | **39** |

All 39 declared system-test edges resolve with linked sources. `RF-SYS-TEST-HELM-DOC-002` is now linked to the dedicated `HELM-UI-001` registration in `source/tests/system/scenarios.mjs`; that registration supersedes the older evidence note about a missing case. The shared C hierarchy/style assertions remain software evidence.

To reproduce the count, run `./check` with matching siblings and umbrella scripts. In `out/coverage.json`, use `forward.system_requirements[<system parent>]`: require the paired `software_refinements` and `system_tests` edges and check `system_test_files[<paired acceptance UID>]`. Use `forward.software_requirements[<paired refinement UID>]`: check `implementation_files` and `software_tests[<paired verification UID>]`. Count nonempty files once per chain, not once per file, relation or supported device.

## What the linked sources actually exercise

- **Umbrella API acceptance, no HELM process:** `scripts/test-document-read.mjs` registers real headless FLOOR and REC with NOC. It reads synthetic saved JSONL through protected HTTP, compares exact tool whitespace and authored frames, checks ordered placeholder/locator and tier scope, and uses REC's collector and library with injected synthetic feed bytes. REC warm upgrade reopens the actual SQLite library through NOC before and after controlled regeneration. The test covers denied image scope and the absent-catalog route, not successful public image retrieval or a catalog-backed client.
- **Umbrella MESS acceptance, no HELM process:** `scripts/test-mess-send.mjs` registers the real MESS process with synthetic Himalaya and loopback Matrix. `scripts/test-mail-documents.mjs` is an invoked assertion helper, not a standalone suite. The tests exercise MIME selection/structure, scoped attachment access, paged overlapping Mail IDs, sync/exact/thread parity, revision retry and reassembly, explicit review/queue, plain and rich chat projection, edits/redaction and in-flight PAT revocation. They do not execute a live provider or prove a client UI/cache workflow.
- **HELM browser sources:** `source/tests/system/document.test.mjs` and `HELM-UI-001` drive real WASM HELM through isolated NOC with synthetic peers. The dedicated case opens an expanded message, verifies six heading levels, mixed inline glyphs and decoration, exact prose flow, soft/hard breaks, block spacing, and sampled foreground/background contrast in After Hours and Cleanroom at 320 and 640 logical pixels. It also uses a trusted browser click to verify safe-link dispatch in each cell without actually opening the destination. Run `node source/tests/system/run.mjs HELM-UI-001` with the instrumented build and a browser content area at least 640 × 640 CSS pixels. The source links do not prove real backend producer conversion or native parity. The umbrella command with `--with-spec --with-host` and HELM Linux `make test analyze` do not execute these browser scenarios or iOS.
- **Software slices:** shared parser/cache, MESS selection/routes, REC feed/description helpers and FLOOR projection have linked component assertions. In particular REC's supplied-description projection is not a video/playlist catalog, and no-catalog rejection is negative evidence only. HELM now has a real thread entry point; the older audit's dormant-helper finding no longer applies. Thread API parity is not proof of offline client state retention.

## Remaining acceptance work

- Verify theme/width behavior and native parity independently on iOS 6; Chromium glyphs and sampled pixels do not establish native glyphs, touch/clipboard behavior, orientation or late-image anchor stability. No ARMv7 time or memory budget is established here.
- Run a joined HELM Mail cutover (warm cache/draft, native thread, scoped attachment, unchanged review/outbox and concurrent usable Chats during a Mail outage). Backend and platform slices do not jointly prove it. Native iMessage and bridge-specific offline/reply semantics are separate from the assembled Matrix tests.
- Keep client-side trust assertions distinct from producer output: FLOOR still preserves authored image/link syntax as data with no granted assets, and a hostile MESS projection does not test a forged canonical body or establish absence of platform side effects.
- Keep source evidence distinct from behavior not asserted here: dispatched FLOOR goals/steer/delegation, end-to-end REC allowed image through actual acquisition/refresh, and catalog-backed video/playlist description UI.
