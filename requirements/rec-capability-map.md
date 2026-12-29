# REC: public feeds in HELM

This is the RSS/Atom slice of [RF-SYS-053](planned-modules.sdoc), not the whole recreation room. One person can read the same collection on several devices. REC owns the collection and reading state. NOC is the only gateway. HELM owns presentation and a disposable local projection. The [StrictDoc requirements](rec-rss.sdoc) specify acceptance; the IDs below preserve the agreed scope.

| Capability | Owner and responsibility | Depends on | Requirement |
|---|---|---|---|
| `rec-01` | REC service, private SQLite storage and authenticated module connection | Existing NOC hub | RF-SW-REC-001 |
| `rec-02` | OPML reconciliation and scheduled RSS/Atom acquisition | rec-01 | RF-SW-REC-002, 003, 013 |
| `rec-03` | Stable item identities, inert Markdown and revisions | rec-02 | RF-SW-REC-004 |
| `rec-04` | Shared read state, receipts and ordered changes | rec-03 | RF-SW-REC-005, 006 |
| `rec-05` | NOC API for HELM | rec-04 | RF-SW-REC-007 |
| `rec-06` | HELM background replication and durable intentions | rec-05, client-store, client-sync | RF-SW-REC-008, 009 |
| `rec-07` | Shared HELM Markdown text and layout | client-viewport | RF-SW-REC-010 |
| `rec-08` | Responsive subscription, article and reader panes | rec-06, rec-07, client-listview | RF-SW-REC-011 |
| `rec-09` | Bounded offline bodies and mediated images | rec-08, existing asset worker | RF-SW-REC-012 |
| `rec-10` | Optional extraction of public article pages beyond feed content | rec-03 | V2, not a prerequisite for reading a feed |

## Audio podcasts (planned V1)

[Podcast requirements](rec-podcasts.sdoc) extend the same feed model. [Verification](rec-verification.sdoc) defines the cases; the [trace audit](rec-trace-audit.md) describes the linked sources and their limits. Build in dependency order:

| Capability | Responsibility | Depends on | Requirement |
|---|---|---|---|
| `rec-podcasts` | Two OPML collections, shared initialization and read state, enclosure references | rec-02 through rec-04 | RF-SW-REC-POD-001 |
| `rec-podcast-media` | Temporary audio, acquisition and NOC delivery | rec-podcasts, rec-05 | RF-SW-REC-POD-002, 003; RF-SW-NOC-POD-001 |
| `rec-playback` | Position, listening history and Up Next | rec-podcasts, rec-06 | RF-SW-REC-POD-004 |
| `helm-podcasts` | Browsing, notes and automatic local copies | rec-09, rec-podcast-media, rec-playback | RF-SW-HELM-POD-001, 002 |
| `helm-player` | Continuous audio and platform controls | helm-podcasts, shared application player | RF-SW-HELM-POD-003 |

The [YouTube media slice](media-capability-map.md) retains its manual downloads, persistent files, local-only playback and video viewing state. Those policies do not govern podcast audio. Both use one active HELM session.

## Feed foundations

Build order: rec-01 → rec-02 → rec-03 → rec-04 → rec-05 → rec-06; rec-07 can stand alone; both lead to rec-08 → rec-09. The client capabilities are defined in HELM `docs/SPEC.md`. HELM is the only RSS client. Do not change the legacy NOC web UI or add a CLI workflow. There is no second client sync worker, device account service or connection from HELM to a publisher to obtain article data.

V1 derives text only from the subscription feed, including summary-only entries. Website scraping, video playback, stars, ranking, search, non-feed providers, personal data import and editing subscriptions in HELM are outside this slice. Public describes the source, not the visibility of subscriptions, history or the API.
