# REC RSS and Podcasts V1 trace audit

Scope: the shared [RSS requirements](rec-rss.sdoc), [podcast requirements](rec-podcasts.sdoc) and [REC verification records](rec-verification.sdoc). The `Refines` and `Verifies` edges describe allocation and verification intent. An inline `Implementation` or `Test` marker links source; it does not establish complete coverage or a passing result. A test linked under a record with several parents may exercise only one of them.

Run `./check` from SPEC with matching sibling checkouts. In `out/coverage.json`, look up each requirement under `forward.software_requirements` or `forward.system_requirements`. `implementation_files`, `software_tests` and `system_test_files` identify resolved source links. The snapshot reports each component's HEAD, dirty flag and source digest: it uses current contents of Git-tracked files and excludes untracked files. Register new test files in `components.json` once tracked, with a `role=Test` marker beside the matching executable assertions; a missing registered file fails `./check`.

## Software evidence

| Verification ID | Software IDs | What the sources actually exercise |
|---|---|---|
| `RF-SWT-REC-001` | `RF-SW-REC-001` | REC `service.test.mjs` and `peer.test.mjs`: checkout-relative startup, invalid roots and peer registration on a disposable hub. |
| `RF-SWT-REC-002` | `RF-SW-REC-002/003/004/012` | REC `feeds.test.mjs`, `collector.test.mjs` and `library.test.mjs`: OPML, normalization, scheduling, conditional fetch and rejection of invalid image bytes; not HELM image cache or runtime decode. |
| `RF-SWT-REC-003` | `RF-SW-REC-005/006` | REC `library.test.mjs`: ordered sync, snapshot continuation, durable receipts and rollback. |
| `RF-SWT-REC-004` | `RF-SW-REC-007` | NOC `rec.test.mjs` and `rec-podcast.test.mjs` exercise route policy with hub fixtures; REC `integration.mjs` uses an actual REC process and isolated NOC listeners. |
| `RF-SWT-REC-005` | `RF-SW-REC-008/009/012` | HELM `rec_test.c`: scripted sync pages, body cache and outbox reconciliation with SQLite; not a browser persistence or native lifecycle run. |
| `RF-SWT-REC-006` | `RF-SW-REC-010/011` | HELM `rec_view_test.c` and `render_loop_test.c`: shared SDL rendering and navigation. The REC `podcast-library.test.mjs` link is server-side collection/history evidence only, not a HELM rendering assertion. |
| `RF-SWT-REC-POD-001` | `RF-SW-REC-013`, `RF-SW-REC-POD-001` | REC `feeds.test.mjs`, `podcast-library.test.mjs`, `service.test.mjs` and `podcast-rpc.mjs`: enclosure selection, shared canonical items, independent OPML replacement, failed initialization and 304 recovery, rollback, and projected metadata. A transaction fault fixture is not equivalent to killing a running process. |
| `RF-SWT-REC-POD-002` | `RF-SW-REC-POD-002/003`, `RF-SW-NOC-POD-001`, `RF-SW-HELM-POD-002` | REC `podcast-audio.test.mjs`, `podcast-library.test.mjs` and `service.test.mjs`: validated bytes, expiry, pin/release, resubscription/eligibility and bounded acquisition. NOC `rec-podcast.test.mjs`: authorization, cancellation and bounded replies. HELM worker, storage and web fixtures cover client policy and adapter slices, not a full device download journey. |
| `RF-SWT-HELM-POD-001` | `RF-SW-REC-POD-004`, `RF-SW-HELM-POD-001/003` | REC `podcast-library.test.mjs`, `service.test.mjs` and `podcast-rpc.mjs`: queue versions, checkpoint/completion and receipt replay. HELM shared SDL, SQLite, session and adapter fixtures cover navigation without a read, offline intents, queue selection and transport policy. The ARM adapter fixture is cross-built, not executed by the cross-check. |

### Commands

Use Node 22.19+ with dependencies installed in the sibling worktrees. From their common parent:

```sh
(cd refAInery-rec && npm test)
node --test refAInery-rec/tests/integration.mjs refAInery-rec/tests/podcast-rpc.mjs
(cd refAInery-noc && node --test tests/rec.test.mjs tests/rec-podcast.test.mjs)
make -C refAInery-helm -j4 test analyze
```

REC's `npm test` selects `tests/*.test.mjs`; it does not select either assembled RPC file or the journeys. The RPC commands need the matching NOC routes and sibling fixtures. HELM's Linux tests exercise shared C and simulated transports, not iOS or a running browser. Use the local [HELM media parity instructions](../../refAInery-helm/docs/MEDIA-PARITY.md) for the separate WASM/Node parity fixture and iOS adapter cross-check.

For the standalone podcast worker and web adapter fixtures, from HELM (these commands are separate from the system journeys):

```sh
sh source/tests/media_worker/run_podcast_cache.sh
node --test source/tests/web_podcast.test.mjs
python3 source/tests/serve_web_media.py 8765
```

The Node run checks in-memory storage and injected network/quota/persistence responses. With the disposable loopback server running, open `http://127.0.0.1:8765/podcasts` in Chromium, click **Play synthetic podcast** at each prompt and record the page result. This adapter fixture uses real OPFS and a browser audio element, not the NOC-hosted WASM client or a publisher connection. The server's `/` is the separate media/ABI fixture (`source/tests/system/web_media_abi_test.c`), which requires a built `build/media-abi/abi.js` and does not run at `/podcasts`. Cross-building the iOS preview and running its adapter checks does not verify the lock screen, Bluetooth or background audio.

## System journeys and platform gaps

- **`RF-SYST-REC-001` and `RF-SYST-REC-002` → `RF-SYS-REC-001/002`.** The linked RSS journey, `refAInery-rec/tests/journey.mjs`, uses seeded text, an isolated REC/NOC stack and the instrumented HELM WASM build (`podman compose run --rm wasm-preview system-test` from HELM). Run `node refAInery-rec/tests/journey.mjs` from the common parent. The second reader is an HTTP actor by default; see REC's README for the optional disposable iOS fixture. The assertions were written for the pre-Podcasts Home caption and REC navigation: confirm or update them for the current News entry point before treating a run as acceptance. The `tests/integration.mjs` link on `002` exercises real peers and independent HTTP clients, not two HELM installations.
- **`RF-SYST-REC-POD-001` → `RF-SYS-REC-POD-001/002`.** REC's `tests/podcast-journey.mjs` targets a 500-item baseline, new audio, shared News initialization on 304, offline completion, retention at the exact deadline, replay, reacquisition and unsubscribe/history through isolated services. The default profile actors model caches, notes and playback; they are not two HELM installations.
- **`RF-SYST-HELM-POD-001` → `RF-SYS-HELM-POD-001`.** The same journey targets two-way handoff and confirmed seeking/queue state, stale edits, ordered completion and a missing next episode. Model playback does not exercise the mini-player across modules, decoder events, locking, backgrounding or Bluetooth commands on real targets.

From the common parent, run the podcast service/projection journey explicitly with `node --test refAInery-rec/tests/podcast-journey.mjs`. It needs FFmpeg for synthetic audio. The separate `node refAInery-rec/tests/podcast-journey.mjs --serve` mode uses the sibling connected `build/wasm-preview` bundle (or `--wasm DIRECTORY`) and OpenSSL for disposable TLS. It supplies a browser URL, a private fixture profile/CA for iOS and a private control socket; it does not drive clients or assert platform outcomes. Use disposable profiles only, and stop the fixture with Ctrl+C.

Record isolated NOC-hosted WASM and iOS results separately, including real offline storage and playback on each, cross-device handoff, and actual iOS lock-screen, background and Bluetooth controls. Neither the headless journey, the web adapter fixture nor a trace export establishes platform acceptance.

## Trace handoff

The REC inventory includes `tests/podcast-journey.mjs` for `RF-SYST-REC-POD-001` and `RF-SYST-HELM-POD-001`. These links are service/projection evidence, not HELM platform acceptance.

Register the following HELM tests in `test_files` once they are Git-tracked. They already have inline markers in the candidate sources:

| Component | Test path | Verification ID |
|---|---|---|
| HELM | `source/tests/media_worker/podcast_cache_test.c`, `source/tests/podcast_platform_test.c` | `RF-SWT-REC-POD-002` |
| HELM | `source/tests/media_ui/podcast_player_test.c` | `RF-SWT-HELM-POD-001` |
| HELM | `source/tests/web_podcast.test.mjs` | `RF-SWT-REC-POD-002`, `RF-SWT-HELM-POD-001` |

The HELM `source/native/rec_outbox.h` marker for `RF-SW-REC-009` and the `source/native/podcast_cache.inc` lifetime markers also enter the export when tracked under the configured production roots; they do not need individual inventory entries.

### Marker follow-ups in sibling repositories

- Add `RF-SW-REC-012` beside REC's scoped `media()` acquisition and image validation in `source/collector.mjs`; the existing HELM body-sync marker does not trace that producer path.
- Keep `RF-SWT-REC-006` on HELM reader/navigation assertions; consider removing that marker from REC's independent OPML/history test, which already has `RF-SWT-REC-POD-001`.
- Where it is shared by podcast playback, mark the iOS remote-control and audio lifecycle code for `RF-SW-HELM-POD-003`. Video-only markers and the existing podcast player links do not identify those particular paths. Link actual platform assertions separately from the headless journey and build-only adapter fixtures.
