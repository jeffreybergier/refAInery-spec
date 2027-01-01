# MESS Mail delta: Read incoming content

Status: canonical Markdown delta proposed; legacy body reads and incoming attachments have partial baseline evidence · Capability: `mail-incoming-content` · Formal requirement: [RF-SW-MAIL-005](mess-mail-daily.sdoc)

Refines message and attachment reading in [RF-SYS-067](mess-system.sdoc); extends the Markdown reading path in [RF-SYS-MAIL-001](mess-mail.sdoc).

## Objective

Read HTML-only and long messages and retrieve incoming files without leaving MESS or opening active email content in the NOC origin.

## Behavior and acceptance

- MESS converts useful HTML first, falling back to literal plain content with line breaks preserved. Return a single Markdown body consistently through sync and bounded on-demand reads. No format switch or raw HTML in HELM.
- Apply the [document contract](mess-documents.sdoc): no scripts, remote images, forms or automatic navigation. Treat all sender-provided markup as untrusted.
- List available attachment names, types, and sizes when supplied. A download must pass the existing NOC authorization boundary and address an exact account, mailbox, message, and part. Downloads are forced as files rather than rendered inline, are bounded, and expose no local paths. Report missing, unavailable, or oversized content without implying the message has no attachments.
- Verify with disposable fixtures: a long Unicode body, mixed and HTML-only bodies, unsafe markup that neither executes nor requests remote resources in a browser, a successful download with exact bytes, unauthenticated denial, and wrong-message and oversized requests.

## HELM attachment extensions

[Preview incoming attachments — V1](SPEC-mail-attachment-preview.md) specifies local JPEG, PNG and literal text previews after an explicit authorized download. NOC continues to force file downloads.

[Attachment limits and system handoff — V3](SPEC-mail-attachment-handoff.md) supersedes V1 size limits. Transfer up to 25 MiB per part; use platform handoff beyond the built-in previews (5 MiB for photos, 512 KiB for text) and for other formats: default application on Mac, system preview or Open In on iOS, and browser download on the web.

## Boundaries

No HTML composition, outbound attachments, remote loading, permanent attachment archive, or direct filesystem paths in the browser.
