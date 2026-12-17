# MESS Mail delta: Reversible inbox triage

Status: implemented · Capability: `mail-inbox-triage` · Formal requirement: [RF-SW-MAIL-006](mess-mail-daily.sdoc)

Refines read and flag state in [RF-SYS-067](mess-system.sdoc); adds reversible moves deferred by [RF-SYS-MAIL-002](mess-mail.sdoc).

## Objective

Triage a mailbox from MESS without deleting mail permanently or mistaking a locally staged change for a server-confirmed one.

## Behavior and acceptance

- In writable accounts, opening a message successfully marks it read via an authenticated mutation, not a side-effecting read endpoint. Provide explicit Mark read/unread and Flag/unflag actions. Failed updates must not be presented as successful. Browsing remains available for read-only accounts, with no mutations.
- Provide Move to mailbox, Archive, Move to Trash, and Restore from Trash. Move stays within the source account. Archive and Trash require an unambiguous native destination with the corresponding role; don't guess by display name. Restore uses a known original mailbox when available, or asks the user to choose a destination. Never expunge or invoke permanent deletion.
- Refresh the visible state after an accepted change and distinguish a locally staged mutation from a confirmed change. Never automatically retry an ambiguous move.
- Verify against disposable fixtures: exact targeting with overlapping IDs, read/unread and flag/unflag round trips, Archive and Trash/restore round trips, absent or ambiguous destination roles, read-only accounts, and rejected unauthenticated or cross-origin mutations.

## Boundaries

Initial write support stays on the existing writable pimdir path. The existing NOC authentication and same-origin mutation boundaries apply. Bulk actions, spam training, permanent deletion, and outbox tracking are out of scope.
