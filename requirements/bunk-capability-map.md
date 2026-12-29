# BUNK V1 — read-only personal information browser

The V1 slice of RF-SYS-077 delivers **BUNK → Contacts** and **BUNK → Calendar**. It implements only the browsing portions of RF-SYS-068/069, subject to RF-SYS-079. It does not close those broader requirements. No search, editing, photos (including contact portraits), outbound actions, reminders, Notes, planner, notifications, or cross-module lookup. No week timeline, year view or dashboard.

| Capability | Contract | Depends on |
|---|---|---|
| `bunk-foundation` | [Module, artwork, navigation and access](bunk-foundation.sdoc) | Existing NOC and HELM |
| `helm-date` | [Shared civil dates](helm-date.sdoc) | Independent |
| `bunk-pim` | [Read-only provider and complete local replication](bunk-sync.sdoc) | `bunk-foundation`, `helm-date` for client window arithmetic |
| `bunk-contacts` | [Address book and card](bunk-contacts.sdoc) | `bunk-pim` |
| `bunk-calendar` | [Month, daily agenda and occurrence](bunk-calendar.sdoc) | `bunk-pim`, `helm-date` |

Build foundation and dates first, then replication, then the two readers. The supported calendar dataset is bounded, not lazy: 12 calendar months back and 24 ahead. Only the replica is trimmed. This is a delivery boundary, not a change to neverest retention or the long-term photo and write requirements.

[Software refinements](bunk-software.sdoc), [software verification](bunk-verification.sdoc),
[system acceptance](bunk-acceptance.sdoc) and the [trace audit](bunk-trace-audit.md)
cover the 14 V1 and shared-date requirements above. Source links and the isolated
synthetic results are not release acceptance.
