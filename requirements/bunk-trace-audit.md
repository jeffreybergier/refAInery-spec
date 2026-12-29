# BUNK V1 trace and evidence audit

The [capability map](bunk-capability-map.md) defines the scope. The six
[software refinements](bunk-software.sdoc), seven [software checks](bunk-verification.sdoc)
and 14 [system acceptance cases](bunk-acceptance.sdoc) cover 13 BUNK V1 system
requirements and the shared HELM civil-date requirement. This is not closure of
`RF-SYS-068`, `RF-SYS-069`, `RF-SYS-077` or `RF-SYS-079`, nor of general NOC
authentication or HELM parity requirements. Search, editing, photos and other
post-V1 workflows remain out of scope.

`Refines` and `Verifies` are trace links, not test results. The HELM browser
ranges in [`bunk-browser.test.mjs`](../../refAInery-helm/source/tests/system/bunk-browser.test.mjs)
link `RF-SWT-BUNK-UI` and partial cases `RF-SYST-BUNK-001`, `002`, `003`,
`SYNC-004`, `CONTACTS-002` and `CALENDAR-004`. Not every system case has a
source marker. The iOS driver, frame observer and pasteboard wrapper link the
UI software check; the signed CLI probes use the existing DATE and SYNC test
sources. NOC auth and slow-read markers support the NOC software check. Explicitly
registered harness files without markers supply test setup, not extra coverage.
The evidence below records the BUNK component and target runs separately from
trace validation and the umbrella test suites.

## Recorded component and headless checks

- **NOC:** `npm test` passed 142 tests. The five
  [slow-read/retry cases](../../refAInery-noc/tests/bunk-slow-read.test.mjs)
  check deferred pickup, deduplication, scope (identity, window/zone and base
  cursor), expiry/failure, bounded concurrency and disconnected retry with
  revocation. [Route tests](../../refAInery-noc/tests/bunk-sync.test.mjs) cover
  opt-in, PAT/session access, revocation during a read, validated windows,
  immutable continuations, reset/deltas, size bounds and redacted errors.
  [Auth tests](../../refAInery-noc/tests/helm-auth.test.mjs) distinguish the
  protected BUNK cache scope from the ineligible trusted-local context, even
  when a PAT is sent to the local context endpoint. This does not equate BUNK
  eligibility with authentication for all other HELM content.
- **HELM host:** Default `make test` and `make analyze` passed. The
  [view fixture](../../refAInery-helm/source/tests/bunk_view_test.c) exercises
  12,002 cards and a 6,000-row agenda with bounded row loading and Back
  restoration at 320×320, 320×480, 390×844 and 1320×760. It also tests section
  jumps, dense and multilingual details, copy via SDL, and injected history
  and access loss. [Host art captures](../../refAInery-helm/docs/bunk-art.md)
  cover 320×320 and 360×640 in both themes; the draw assertions do not test
  discovery or label readability. The [browser adapter test](../../refAInery-helm/source/tests/noc_browser_test.mjs)
  skips BUNK for local/legacy contexts without losing HELM and checks a scoped
  401. The [worker fixture](../../refAInery-helm/source/tests/bunk_sync_test.c)
  uses scripted pages and separate SQLite connections. A BUNK 404 hides access
  even while a writer lock blocks cleanup, a BUNK 403 denies BUNK, and an
  unrelated resource 403 does not revoke the session (a session 401 does).
  These checks are not a target lifecycle or credential audit.
- **PIM and HTTPS E2E:** [Provider tests](../../refAInery-noc/tests/bunk-provider.test.mjs)
  recorded 15 passes with real Cardamum/Calendula on synthetic neverest stores,
  a CLI contract double and direct field checks. `make test-bunk-e2e` passed:
  the [runner](../../refAInery-helm/scripts/test-bunk-e2e.mjs) seeds a disposable
  store with the [NOC fixture](../../refAInery-noc/tests/bunk-provider-fixture.mjs),
  runs the real provider via isolated NOC HTTPS/PAT, and drives a
  [headless C sync probe](../../refAInery-helm/source/tests/bunk_e2e.c) against
  fresh HELM SQLite. It is neither browser nor iOS UI evidence.
- **Civil dates and builds:** The [dependency review](../../refAInery-helm/docs/date.md)
  identifies c-dt `ec816133a1d5247337fe1cd8528ddb889cba763a` (BSD-2-Clause).
  Identical vectors passed on host and WASM/Node in UTC, Asia/Tokyo,
  America/New_York, Europe/Berlin and Pacific/Apia, and on the signed ARMv7
  probe in the iOS 6 guest (`UTC0` for UTC). Both normal shipping builds
  (iOS and WASM) passed under Podman. ARM64 compiled, not run. The browser
  journeys did not run the civil-date vector matrix.

The HTTPS E2E freezes today at 2028-02-29 in America/New_York and compares 112
contacts and 1,098 occurrences across the complete leap-day window. It checks
scoped identities, exclusion of raw/private fields and VTODOs, exact window
edges and all-day overlap, exclusive midnight, DST, and bounded expansion of an
old series with moves, cancellations and exclusions. Disabled transport still
allows a headless SQLite reopen with unseen data. External edits and deletions,
a nonfinal-page interruption, retry/fresh-load equality, two no-op retries, a
seeded day rollover and Tokyo recomputation exercise replication, not an
in-app automatic day change. On HELM `390bae8` and NOC `5305537`, the
same-zone rollover transferred one delta page versus 14 pages for a fresh
load. The test asserted a tombstone for a departing occurrence, an upsert
for an entering occurrence and unchanged spanning occurrence and contacts.
Changing the display zone to Asia/Tokyo forced a full refresh. Revoking the
PAT denies its bound session and
clears private data in the probe. Source fingerprints and watches check for
fixture writes or writer locks during BUNK reads, not concurrent operation of
an upstream sync service.

## Recorded target journeys (partial)

Both journeys below passed again on the matching code after the date-roll
edits. Neither crossed midnight or exercised an in-app day or zone transition.
The normal iOS and WASM builds and static checks also passed after those edits.

- **NOC-hosted WASM:** [Browser report and commands](../../refAInery-helm/docs/bunk-browser.md),
  run `refAInery-helm/build/system-tests/bunk-1798542981625/`: 12 checks passed,
  none skipped (five harness checks, one fixture test, six `pw` browser cases).
  Both journeys ran at narrow and wide widths after NOC disconnected, opening
  unseen records with Back and scroll restoration. The narrow links case
  checked a contact and two distinct occurrences via fragments, full document
  reload and browser Back/Forward, plus an absent occurrence. In a separate
  case, a real MESS-history 401 after PAT revocation hid the canvas and it
  stayed hidden on fragment retry; the unrelated MESS attachment 403 in the
  readers cases did not revoke BUNK. A trusted click copied the exact second
  address **to the clipboard stub only**. The 320×320 selector screenshots
  show both themes, one readable BUNK label and two berths, with activation
  tested in both. These runs used instrumented WASM, disposable PAT sessions
  and normalized fixture rows, not the normal shipping bundle or PIM provider.
- **ARMv7 iOS 6.0:** [Disposable VM procedure](../../refAInery-helm/docs/bunk-ios.md),
  local evidence `refAInery-helm/build/bunk-ios/run-fktjrrnb/trace.log` and
  `probes.log`. The separate fixture IPA used a file profile, not production
  Keychain, and the real UIKit/SDL client, SQLite worker and TLS transport
  connected to a protected NOC HTTPS listener with a test-only PAT. It synced
  24 contacts from normalized fixture rows, then completed both journeys
  disconnected. Back restored the contact scroll position and returned from
  the occurrence to the agenda; Hide All/Show All removed/restored its row.
  The guest checked the exact Note string twice in the general pasteboard,
  **not** the second address. The frame observer checks pane state, not pixel
  parity. The signed date and scripted worker CLI probes ran separately from
  that journey; the worker probe uses simulated responses, not guest HTTPS.

## Reproduce from the normal umbrella

Use matching sibling checkouts, initialized HELM submodules, and the normal
host and SDK prerequisites in the [HELM README](../../refAInery-helm/README.md).
Use the [PIM test prerequisites](../../refAInery-noc/docs/bunk-provider.md)
(real CLI tools and the io-pimdir fixture migration or `BUNK_TEST_SCHEMA`)
for full provider/E2E coverage; inspect skips. No deployed services,
production profiles or live personal data are needed.

```sh
(cd refAInery-noc && npm ci && npm test)
make -C refAInery-helm -j4 test analyze
make -C refAInery-helm test-bunk-e2e
(cd refAInery-helm && podman compose run --rm --no-deps wasm-preview date-test)
(cd refAInery-helm && podman compose run --rm ios-preview)
(cd refAInery-helm && podman compose run --rm wasm-preview)
```

For the browser fixture, use the graphical `pw` prerequisites in the browser
report and run from the umbrella in Bash:

```sh
(
  cd refAInery-helm
  node --test source/tests/system/{harness,floor-sample}.test.mjs
  podman compose -p bunk-ui run --rm --no-deps wasm-preview system-test
  node --test --test-concurrency=1 source/tests/system/{bunk,bunk-browser}.test.mjs
)
```

For iOS, build the separate fixture IPA from the umbrella, then follow the
[guest setup, run and teardown](../../refAInery-helm/docs/bunk-ios.md) from
HELM. Use only a fresh disposable session. The
[builder](../../refAInery-helm/scripts/build_bunk_ios.py),
[driver](../../refAInery-helm/scripts/test_bunk_ios.py) and
[NOC fixture](../../refAInery-helm/scripts/bunk-ios-noc.mjs) are separate from
the normal preview path.

```sh
(cd refAInery-helm && podman compose run --rm --entrypoint python3 ios-preview -B scripts/build_bunk_ios.py)
```

Run the trace export from the normal umbrella, with a real `scripts/` directory
and all registered sibling inputs present in their checkouts' Git indexes:

```sh
refAInery-spec/check
```

The checker uses tracked working-tree bytes and does not execute tests or
import their results. See the [spec README](../README.md#check-the-trace) for
StrictDoc setup and scope options.

## Acceptance still open

Repeat the [system cases](bunk-acceptance.sdoc) with equivalent isolated
synthetic inputs and compare expected results across host and each supported
target. Host large lists and headless replica equality do not establish either
target's behavior at that size. Outstanding checks include normal/minimum
selector comparisons on both targets, target parity for large mixed-script
ordering and exhaustive field/layout cases, platform second-address clipboard,
cold offline reopen, visibility persistence and independence from refresh,
window edges and reconnect/selection behavior, live-in-app interruption and
date/zone changes, exact multi-zone agenda membership, and sign-out, profile
switching and cross-profile/privacy diagnostics. Missing fixture IDs do not
prove object-level access denial, and disconnected browsing does not prove the
worker never attempts a retry. No full acceptance, deployment or real personal
data use is claimed; live personal data is not an acceptance prerequisite.
