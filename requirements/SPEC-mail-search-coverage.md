# MESS Mail delta: Search and history coverage

Status: implemented · Capability: `mail-search-coverage` · Formal requirement: [RF-SW-MAIL-004](mess-mail-daily.sdoc)

Refines search and history coverage in [RF-SYS-067](mess-system.sdoc); extends mailbox browsing from [RF-SYS-MAIL-001](mess-mail.sdoc).

## Objective

Find mail by sender, subject, or message body without paging through a mailbox, and distinguish a genuine empty result from a search of incomplete or unknown local history.

## Behavior and acceptance

- Search the selected account and mailbox by Sender, Subject, or Body, with an explicit clear action. Result pages preserve the same scope, field, and query; changing any of them restarts pagination. A hit opens the exact source message even when IDs overlap across accounts or mailboxes.
- Use Himalaya's existing pimdir search index for body search. If a backend does not offer indexed body search, explain that Body search is unavailable; do not fetch, scan, or reindex messages in MESS to compensate.
- Show history coverage on mailbox and search views. When the backend reports a bounded history window, show the boundary. For body search, distinguish missing local bodies or index lag when the backend reports them. When coverage is unavailable, say so. An empty result on partial or unknown coverage must not imply a complete search of server history; a backend failure must not be shown as an empty result.
- Verify against disposable fixtures: overlapping message IDs, a multipage query, a term present only in an indexed body, an empty body search with missing or not-yet-indexed bodies, an unsupported backend, a complete empty result, unknown coverage, and a backend failure. No request may start sync or read the underlying mail database directly.

## Boundaries

Use the configured mail interface. Cross-account search, triggering server sync, and adding a separate mail index are out of scope. Existing browse behavior remains available when search or coverage isn't supported.
