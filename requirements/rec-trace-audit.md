# REC RSS and Podcasts V1 trace audit

Scope: the shared [RSS requirements](rec-rss.sdoc), [podcast requirements](rec-podcasts.sdoc) and [REC verification records](rec-verification.sdoc). The `Refines` and `Verifies` edges describe allocation and verification intent. An inline `Implementation` or `Test` marker links source; it does not establish complete coverage or a passing result. A test linked under a record with several parents may exercise only one of them.

Run `./check` from SPEC with matching sibling checkouts. In `out/coverage.json`, look up each requirement under `forward.software_requirements` or `forward.system_requirements`. `implementation_files`, `software_tests` and `system_test_files` identify resolved source links; the software and system test IDs are nested under the requirements they verify. The snapshot reports each component's HEAD, dirty flag and source digest. It uses the working-tree contents of Git-tracked files, so a dirty snapshot can include markers not yet in the recorded commit. Untracked files are excluded. Test files must be registered in `components.json` as well as marked in source.

The inventory covers HELM's podcast cache, storage, player and browser adapter fixtures, alongside the existing iOS adapter/sample and web ABI tests. HELM's `.inc` files and Objective-C implementation files are scanned under the production roots, including the lifetime markers in `source/native/podcast_cache.inc`. The shared RSS initialization requirement `RF-SW-REC-013` links to REC's library and subscription implementation and to `RF-SWT-REC-POD-001`.

## Software evidence

| Verification ID | Software IDs | What the sources actually exercise |
|---|---|---|
| `RF-SWT-REC-001` | `RF-SW-REC-001` | REC `service.test.mjs` and `peer.test.mjs`: checkout-relative startup, invalid roots and peer registration on a disposable hub. |
| `RF-SWT-REC-002` | `RF-SW-REC-002/003/004/012` | REC `feeds.test.mjs`, `collector.test.mjs` and `library.test.mjs`: OPML, normalization, scheduling, conditional fetch and rejection of invalid image bytes; not HELM image cache or runtime decode. |
| `RF-SWT-REC-003` | `RF-SW-REC-005/006` | REC `library.test.mjs`: ordered sync, snapshot continuation, durable receipts and rollback. |
| `RF-SWT-REC-004` | `RF-SW-REC-007` | NOC `rec.test.mjs` and `rec-podcast.test.mjs` exercise route policy with hub fixtures; REC `integration.mjs` uses an actual REC process and isolated NOC listeners. |
| `RF-SWT-REC-005` | `RF-SW-REC-008/009/012` | HELM `rec_test.c`: scripted sync pages, body cache and outbox reconciliation with SQLite; not a browser persistence or native lifecycle run. |
| `RF-SWT-REC-006` | `RF-SW-REC-010/011` | HELM `rec_view_test.c` and `render_loop_test.c`: shared SDL rendering and navigation. |
| `RF-SWT-REC-POD-001` | `RF-SW-REC-013`, `RF-SW-REC-POD-001` | REC `feeds.test.mjs`, `podcast-library.test.mjs`, `service.test.mjs` and `podcast-rpc.mjs`: enclosure selection, shared canonical items, independent OPML replacement, failed initialization and 304 recovery, rollback, and projected metadata. The transaction fault fixture verifies rollback, not process death. |
| `RF-SWT-REC-POD-002` | `RF-SW-REC-POD-002/003`, `RF-SW-NOC-POD-001`, `RF-SW-HELM-POD-002` | REC `podcast-audio.test.mjs`, `podcast-library.test.mjs` and `service.test.mjs`: validated bytes, expiry, pin/release, resubscription and bounded acquisition. NOC `rec-podcast.test.mjs`: equivalent access for valid PATs and trusted loopback, per-token revocation, request integrity, cancellation and bounded replies. REC `podcast-journey-auth.test.mjs`: the same equal single-user access and independent per-token revocation over the real REC and NOC stack, with distinct cache scopes per PAT and the dedicated loopback listener, side-effect-free rejection and receipt retries. HELM `podcast_cache_test.c` checks worker policy, expiry, resume and stale replies with injected inputs; `podcast_platform_test.c` checks native storage and bounded temporary leases. The web adapter and separate WASM ABI fixtures cover browser storage and transport adapter behavior, not a device download through NOC. |
| `RF-SWT-HELM-POD-001` | `RF-SW-REC-POD-004`, `RF-SW-HELM-POD-001/003` | REC `podcast-library.test.mjs`, `service.test.mjs` and `podcast-rpc.mjs`: queue versions, checkpoint/completion and receipt replay. HELM `podcast_player_test.c`, `media_session_test.c`, `rec_test.c`, `rec_view_test.c` and `render_loop_test.c` exercise queue selection, offline intents, navigation without a read and simulated playback events. The browser adapter fixture checks real media element events. The iOS C sample checks playback advancement on the host. The Objective-C adapter fixture adds podcast rate, seek/end and MP3 timing assertions, but the cross-check only compiles, analyzes and links it. The separate iOS locked-queue assertion checks REC snapshots from a live run. |

### Software test commands

Use Node 22.19+ with locked dependencies installed in the matching sibling worktrees. From their common parent:

```sh
(cd refAInery-rec && npm test)
node --test refAInery-rec/tests/integration.mjs refAInery-rec/tests/podcast-rpc.mjs
(cd refAInery-noc && node --test tests/rec.test.mjs tests/rec-podcast.test.mjs)
make -C refAInery-helm -j4 test analyze
```

REC's `npm test` selects `tests/*.test.mjs`; run the assembled RPC tests and journeys explicitly. HELM's `test` target includes `test-media` (the three host podcast fixtures and the iOS C sample) and the Node part of `web_podcast.test.mjs` (memory storage and injected network, quota and persistence responses). It does not open a browser or run an iOS binary.

From HELM, run the standalone browser fixture with `python3 source/tests/serve_web_media.py 8765`. Open `http://127.0.0.1:8765/podcasts` in Chromium, click **Play synthetic podcast** at each prompt and record the page result. This checks real OPFS, playback rates, pause, natural end versus seek to end, and temporary memory release using a browser audio element. It is not the NOC-hosted WASM client. The server's `/` instead runs the media/ABI fixture (`source/tests/system/web_media_abi_test.c`) with a built `build/media-abi/abi.js` and its WASM companion.

For the iOS cross-check, build the connected preview from HELM and use the SDK environment for the adapter check:

```sh
podman compose run --rm ios-preview
podman compose run --rm --entrypoint python3 ios-preview source/iOS/tests/check.py source/shared
```

The cross-check runs the host sample and checks the ARM slices without running the Objective-C fixture on iOS. See [HELM's media checks](../../refAInery-helm/docs/MEDIA-PARITY.md) for the separate WASM/Node parity command.

## System journeys and platform acceptance

- **`RF-SYST-REC-001` and `RF-SYST-REC-002` → `RF-SYS-REC-001/002`.** REC's `tests/journey.mjs` uses seeded text, isolated REC and NOC, and instrumented HELM WASM. It enters News through REC and checks that a pending offline reading action survives reload. The second reader is an HTTP actor by default; see the [REC README](../../refAInery-rec/README.md) for the optional disposable iOS run. The `tests/integration.mjs` link on `002` uses a real REC peer and independent HTTP clients, not two HELM installations.
- **`RF-SYST-REC-POD-001` → `RF-SYS-REC-POD-001/002`.** REC's `tests/podcast-journey.mjs` checks a 500-item baseline, new audio, shared News initialization on 304, offline completion, expiry at the exact deadline, replay, reacquisition and retained history after unsubscribe through isolated services.
- **`RF-SYST-HELM-POD-001` → `RF-SYS-HELM-POD-001`.** The same file checks automatic Up Next, short restart, two-way long-item handoff, ignored legacy queue order, a frozen local snapshot across new arrivals, ordered completion and an unavailable next episode. Both podcast journeys use Node clients with independent files and cursors, in-memory outboxes and synthetic playback events, not HELM installations.

From the common parent, build the instrumented WASM bundle for the News journey and run the podcast service/projection journey separately. The podcast runner needs FFmpeg with WAV and MP3 encoding.

```sh
(cd refAInery-helm && podman compose run --rm wasm-preview system-test)
node refAInery-rec/tests/journey.mjs
node --test refAInery-rec/tests/podcast-journey.mjs
```

For live podcast checks, build the connected WASM bundle and start the isolated fixture (requires OpenSSL for disposable TLS):

```sh
(cd refAInery-helm && podman compose run --rm wasm-preview)
node refAInery-rec/tests/podcast-journey.mjs --serve
```

To reuse the instrumented bundle from the common parent, add `--wasm refAInery-helm/build/wasm-system`. The fixture supplies a NOC-hosted browser URL, a private fixture profile/CA for iOS and a private control socket; it does not drive clients or assert platform outcomes. Follow the [REC live fixture instructions](../../refAInery-rec/tests/podcast-journey-README.md), use only disposable profiles, and stop the fixture with Ctrl+C.

### iOS locked-queue assertion (`RF-SWT-HELM-POD-001`)

In the live fixture on a disposable iOS target, verify that automatic Up Next begins with **Dawn Dispatch** then **Bridge Report** and save the redacted REC `GET /inspect` response as `03-rec-queued.json` before playback. Start the first episode, lock the target, and save `locked-NN.json` snapshots from the fixture control socket every two seconds without waking it. Let the queue play without further input and save `13-rec-completed.json` before unlocking. From the common parent, run:

```sh
python3 refAInery-helm/source/iOS/tests/locked_podcast_assert.py /path/to/exports
```

The script matches the two titles (override with `--first` and `--second`). Both short episodes must start unread in publication order and retain zero resume positions. The first must report listening while the successor stays untouched. After the first completes, the successor must report at least two distinct listening timestamps while unread. Both must finish read, with positive completion timestamps in playback order. This checks reported listening activity, not exact decoder positions.

These are REC state checks, not proof of lock state, audible playback, natural EOF, or what happened between samples. Record how the device was locked and capture separate screen-off or lock-screen evidence. The script does not drive iOS or test lock-screen or Bluetooth controls.

Record actual WASM and iOS results separately: offline storage and playback, cross-device handoff, the Now Playing shortcut across modules, and iOS lock-screen, background and Bluetooth controls. The headless journeys, adapter checks and trace export do not establish platform acceptance.
