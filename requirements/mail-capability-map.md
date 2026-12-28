# MESS Mail: Daily-driver capability map

| Capability | Responsibility | Depends on |
|---|---|---|
| [`mail-search-coverage`](SPEC-mail-search-coverage.md) | Find mail in a selected mailbox and explain which history was searched | Existing MESS Mail browse and authorization |
| [`mail-incoming-content`](SPEC-mail-incoming-content.md) | Read canonical Markdown from long and HTML messages and download incoming attachments | Existing MESS Mail message identity and authorization |
| [`mail-inbox-triage`](SPEC-mail-inbox-triage.md) | Change read/flag state and move mail reversibly | Existing MESS Mail message identity, mailbox discovery, and authorization |

Build order: search and coverage → incoming content → inbox triage. None of the three capabilities requires another to ship. All continue to use Himalaya and the existing store; Neverest owns sync. Outbox tracking, outbound attachments, forwarding, and account expansion are separate work.
