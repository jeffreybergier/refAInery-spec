# MESS Mail delta: Read incoming content

Status: implemented · Capability: `mail-incoming-content` · Formal requirement: [RF-SW-MAIL-005](mess-mail-daily.sdoc)

Refines message and attachment reading in [RF-SYS-067](mess-system.sdoc); extends the plain-text reading path in [RF-SYS-MAIL-001](mess-mail.sdoc).

## Objective

Read HTML-only and long messages and retrieve incoming files without leaving MESS or opening active email content in the NOC origin.

## Behavior and acceptance

- Choose the message view by its content type: plain text when a plain-text part is present, HTML when only HTML is present. Offer an explicit Auto, HTML and plain-text view choice so the user can override the content-type default and hold an explicit view across messages until changed. Offer the rest of a truncated plain-text message on demand, using bounded responses.
- Render email HTML in an isolated, inert view: no scripts, remote requests, forms, or automatic navigation. Treat all sender-provided markup as untrusted. No remote-content opt-in in this slice.
- List available attachment names, types, and sizes when supplied. A download must pass the existing NOC authorization boundary and address an exact account, mailbox, message, and part. Downloads are forced as files rather than rendered inline, are bounded, and expose no local paths. Report missing, unavailable, or oversized content without implying the message has no attachments.
- Verify with disposable fixtures: a long Unicode body, mixed and HTML-only bodies, unsafe markup that neither executes nor requests remote resources in a browser, a successful download with exact bytes, unauthenticated denial, and wrong-message and oversized requests.

## Boundaries

No HTML composition, outbound attachments, remote loading, permanent attachment archive, or direct filesystem paths in the browser.
