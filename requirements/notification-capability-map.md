# HELM synchronization and local notifications — approval draft

**Proposed, Stage 1 only.** This is the review index for 94 system requirements. Each has a verification scenario, not a test result. Approval would authorize software refinement, not release, a container publication or a claim of platform parity. No approved requirement is changed by this draft.

## What a user will see

A Calendar reminder can fire on a supported Apple device even when HELM has quit, **if HELM registered it beforehand**. A new Matrix message cannot alert until that installation synchronizes. A closed web tab cannot be relied on to fire future reminders. Browser clicks open the exact existing HELM destination, preferably in the already-open tab. Apple requests carry that same destination now; navigating on a tap is later work.

NOC says only **which section may be stale**. For example, `event: changed` with `data: {"section":"mess.matrix"}` requests an ordinary read. A hint does not contain the message, identify a resource, change a cursor or produce an alert. Losing the entire stream affects latency, not correctness. The normal authorized read must distinguish new arrivals from old history. That can require more source facts in normal sync, not a second history in SSE.

HELM stores both immediate and future decisions locally. The native schedule is a bounded copy of upcoming work, not the source of truth. Delivery is per installation. No APNs, Web Push, remote push credentials, server notification queue or cross-device acknowledgement. Neither submission nor a passing spec check proves an alert reached a person.

## Decisions to review

These are **proposed defaults**, not existing behavior. Approve the set or cite the IDs below to change individual decisions.

| Choice | Proposal | Requirements (suffix within group) |
|---|---|---|
| First use | Master off. Explicit opt-in; generic previews, badge and sounds off by default. No import storm. | UI 001–007; NOTIFY 003 |
| Calendar | Existing display alarms only, independent of agenda visibility. A pending unsubmitted alarm may catch up less than five minutes late. | BUNK 002, 006–007 |
| MESS | Incoming messages and replies, including bridges; Inbox by default for mail. Suppress immediate content already visible in the focused view. | MESS 001–008; UI 006 |
| REC | All enabled podcast feeds; only explicitly selected YouTube playlists. A playlist addition is not a channel upload. | REC 001–006 |
| FLOOR | Terminal goals and independent completed/failed turns. No start alerts; cancellation opt-in; managed children off. One root outcome, not a second session alert. | FLOOR 001–007 |
| Reconnect | Admit only provably fresh unseen events after a known baseline. Expire Matrix at 1 hour, mail at 12 hours, REC/FLOOR at 24 hours. | NOTIFY 003–004, 009 |
| Platform exceptions | Browser activation in V1, Apple payload and library response support now but HELM tap navigation later. No emulation on unsupported Macs. | LINK 003–007; PLATFORM 002–006; AI 009 |
| Discovery | Require FLOOR and Matrix hints; use hints for other sources when available, bounded reconciliation otherwise. No manual provider refresh. | SYNC 001–008; CHANGES 001–008 |

Outside V1: News, channel-upload discovery, downloads and failed-outbox alerts, quiet hours, digests, default alarms on events without provider alarms, external Apple URL scheme registration and Apple HELM tap navigation. A section can participate in sync without being eligible for notifications. References to grouped alerts or standalone videos constrain destinations if provided; they do not require those features.

## Capability map and review links

Each link names a StrictDoc group. Append a three-digit suffix to the UID prefix, e.g. `RF-SYS-HELM-NOTIFY-LINK-004`. Dependencies are capability boundaries, not source-file or scheduling mandates.

| Capability | UID prefix and proposed system requirements | Depends on |
|---|---|---|
| `sync` | [RF-SYS-SYNC](sync-system.sdoc) · ordinary replication and reconciliation | Existing authorized reads |
| `changes` | [RF-SYS-CHANGES](changes-system.sdoc) · optional coarse SSE transport | sync |
| `local-intents` | [RF-SYS-HELM-NOTIFY](helm-notification-system.sdoc) · baseline, persistence, privacy and identity | sync |
| `destinations` | [RF-SYS-HELM-NOTIFY-LINK](helm-notification-navigation.sdoc) · canonical routes and browser clicks | local-intents, existing HELM navigation |
| `scheduler` | [RF-SYS-HELM-SCHEDULE](helm-notification-scheduling.sdoc) · deadlines and recovery | local-intents |
| `apple-center` | [RF-SYS-AI-NOTIFY](altivec-notification-system.sdoc) · reusable AltivecIntelligence contract | None; independent of HELM |
| `adapters` | [RF-SYS-HELM-NOTIFY-PLATFORM](helm-notification-platform.sdoc) · Apple and browser handoff | scheduler, destinations, apple-center on Apple |
| `preferences` | [RF-SYS-HELM-NOTIFY-UI](helm-notification-settings.sdoc) · consent, privacy and overrides | local-intents, adapters |
| `calendar` | [RF-SYS-HELM-NOTIFY-BUNK](helm-notification-bunk.sdoc) · occurrence reminders | sync, preferences, destinations, scheduler |
| `goals-sessions` | [RF-SYS-HELM-NOTIFY-FLOOR](helm-notification-floor.sdoc) · goal and turn outcomes | sync, preferences, destinations |
| `chat-mail` | [RF-SYS-HELM-NOTIFY-MESS](helm-notification-mess.sdoc) · Matrix and incoming mail | sync, preferences, destinations |
| `feeds-playlists` | [RF-SYS-HELM-NOTIFY-REC](helm-notification-rec.sdoc) · podcast and playlist additions | sync, preferences, destinations |

Suggested review order: sync and changes → local intents, scheduling and destinations → Apple center, adapters and preferences → Calendar and FLOOR → MESS and REC. The Apple library can evolve independently. Notification correctness must not depend on shipping SSE first.

## Existing contracts and proposed amendments

- **Approval decision — platform parity.** [RF-SYS-HELM-002](helm-system.sdoc) forbids releasing unequal workflows. Before release, explicitly amend it to allow only the notification capability differences in PLATFORM 003–006 and LINK 004–007: no native alerts on unsupported Macs, no reliable web deadlines while suspended or closed, OS-dependent controls and inspection, and deferred Apple HELM tap navigation. Keep shared policy, stored destinations and all other parity obligations. Without that amendment the existing release gate stands. [RF-SYS-HELM-003](helm-system.sdoc) already supplies canonical identity; do not introduce a second URL syntax.
- **Extend BUNK scope, not the read-only detail.** [BUNK V1](bunk-capability-map.md) excludes notifications. Add reminders as a follow-on capability; [RF-SYS-BUNK-CALENDAR-004](bunk-calendar.sdoc) and [RF-SYST-BUNK-CALENDAR-004](bunk-acceptance.sdoc) still prohibit notification actions on the occurrence detail. Put choices in HELM settings. Preserve [RF-SYS-BUNK-SYNC-001–004](bunk-sync.sdoc) and authorized local PIM boundaries. Extend normal occurrence data with structured alarms at refinement.
- **Preserve authoritative feeds.** [RF-SYS-050/051, 034/035, 040/042, 071/072](noc-system.sdoc) still govern recovery, streaming limits, serving and authority. The hint stream is not the ordered data feed. Refine [RF-SW-NOC-002, 009–011](noc-software.sdoc) for route admission and shared monitoring. Keep [RF-SYS-HELM-001](helm-system.sdoc) and [RF-SW-HELM-001/008](helm-software.sdoc): automatic replication, no new manual refresh control, no client-driven provider collection. Validate coverage especially for request-driven mail and BUNK reads.
- **Source gaps to refine, not guesses from list changes.** Preserve [Matrix receipt semantics](helm-chat-receipts.sdoc), [mail placement identities](mess-mail.sdoc), [podcast identity](rec-podcasts.sdoc), [YouTube occurrence and collection policies](rec-youtube.sdoc) and [FLOOR job identity](helm-system.sdoc). Ordinary sync must distinguish actual incoming events, complete envelope changes, playlist additions and terminal outcomes absent from active queues. No private module database access by HELM. Specify retention, coverage signaling, polling bounds and retry limits in Stage 2.
- **Independent library change.** AI requirements describe the proposed contract for AltivecIntelligence, not a change to that repository or evidence that a released container implements it. Preserve the existing convenience API for other consumers. No HELM-specific navigation in the library.

## Verification boundary

Use isolated synthetic profiles, controllable time and recording adapters for replay, races, privacy and failure cases. Compare native and web decisions from identical fixtures. Separately verify browser ownership and clicks, legacy Apple availability, permission behavior, real scheduling while terminated and distributed library compatibility. A simulated backend cannot establish OS delivery. Track unavailable targets and deferred navigation explicitly. Software refinements, test IDs, execution evidence and implementation trace links follow review; none are asserted here.
