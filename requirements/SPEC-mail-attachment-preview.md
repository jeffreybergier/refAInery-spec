# HELM Mail delta: Preview incoming attachments — V1

Historical baseline: [V3](SPEC-mail-attachment-handoff.md) replaces the file and pixel limits, unsupported-file behavior and related tests below.

Status: proposed · Capability: [mail-incoming-content](SPEC-mail-incoming-content.md) · Refines [RF-SW-HELM-006](helm-software.sdoc) and [RF-SW-MAIL-005](mess-mail-daily.sdoc). Inherits [RF-SW-MESS-DOC-002](mess-documents.sdoc).

## Objective

Read a file attached to an email without leaving HELM. On iOS and WASM the same shared reader shall preview JPEG, PNG and text documents. NOC continues to deliver authorized files, never sender-controlled pages. HELM interprets the downloaded bytes locally, separately from the message body.

## Finding and opening a file

- Show attachments between the envelope and body, including inline MIME parts exposed by MESS. List each part separately even when names repeat. Show name, type and size when supplied. Keep the list usable on attachment-only messages and for the selected member of a thread.
- Show known metadata on cached messages without blocking the reader. Distinguish unknown or unavailable metadata from a confirmed empty list. When online, obtain missing metadata for the selected message. Do not fetch attachment bytes during sync, message or thread opening, or list display, even for thumbnails.
- Only explicit selection may retrieve the part. Use the existing authenticated NOC attachment download with the selected account, native mailbox, message ID and part ID, never a thread root in place of a member. Retain forced file disposition and the 4 MiB per-file ceiling. Do not request a known oversized part. Do not trust a missing or understated size.
- Show loading and allow Back during retrieval and preview. Restore the same message, thread position and scroll offset without changing read state. Ignore late results after dismissal, selection or profile changes. Never display a different part as a fallback.

## One photo modal for chat and mail

Upgrade HELM’s existing chat message photo modal (`PRESENT_PHOTO` in `source/shared/presentation.h`, drawn in `source/shared/controls.h`). Both received chat photos and mail JPEG/PNG attachments shall use that same modal and shared C code for layout, zoom, pan, gesture handling and dismissal. Do not create a mail-specific image viewer. Keep retrieval, authorization and cache identity specific to each source. The mail format restrictions do not narrow existing chat support.

- Open each image centered at aspect-preserving fit. Pinch in or out continuously around the midpoint of the fingers, keeping the pictured detail under that point where bounds allow. Stop at fit when zooming out. Provide an obvious way to reset to fit in one action.
- While enlarged, allow one-finger drag to pan to every edge. Clamp movement so the image cannot be lost offscreen; center any axis that fits. On desktop provide pointer-centered wheel zoom and mouse-drag pan without requiring touch hardware.
- Consume the whole pinch or pan, including the last finger lifting. Do not turn it into a tap, swipe-to-dismiss, page zoom or scroll of the underlying conversation or mail. Preserve existing tap and swipe dismissal at fit. While enlarged, drags pan rather than dismiss; explicit close and Back remain available.
- Keep the view stable when a chat thumbnail is replaced by the full image. On dismissal restore the originating chat or message at its prior position. Reset zoom and pan for the next opening, even across a switch between chat and mail.

## What counts as previewable

- **JPEG and PNG:** Validate the actual image data, not just a name, MIME label or signature. Show the whole image initially, preserving aspect ratio. Allow zoom and pan to inspect details and a return to fit. Enforce a shared decoded pixel and memory budget before allocating the full image. Reject malformed images or dimensions beyond that budget without losing the reader.
- **Text:** Accept any safely decodable plain character stream, regardless of extension or MIME type. A suffix or `text/*` label is neither necessary nor sufficient. Include extensionless files, source code, logs, configuration, JSON, XML, Markdown and HTML source. Support at least UTF-8 with or without BOM (including ASCII) and BOM-marked UTF-16LE/BE. Honor supported declared charsets for other encodings. Reject invalid decoding, decoded NULs and binary control data; allow tabs and line breaks. Identify known binary and rich file formats such as PDF before the text fallback, even if their bytes are printable.
- **Literal display:** Show scrollable, read-only text with indentation and line breaks preserved. Wrap or allow horizontal scrolling so long lines remain readable. Make the entire accepted document reachable; identify an empty file explicitly. Never interpret markup, execute code, activate links or fetch embedded resources. These rules apply to attachments, not the canonical Markdown message body.
- **Other files:** Keep the attachment visible and explain that preview is unsupported. Do not offer an action that cannot work. Distinguish unsupported content from corrupt data, size or resource limits, offline access, missing parts and denied access. Allow retry after transient failure without reopening the message.

## Acceptance on both clients

Use disposable fixtures and capture requests. These are proposed checks, not evidence of implementation.

1. Open a cached attachment-only message, then a thread with overlapping message IDs across mailboxes and duplicate filenames. Verify zero part downloads until selection, the exact requested owner and part, and correct bytes. Go Back while loading and switch members; no late preview appears. Verify scroll position and unread state.
2. Open a JPEG and a transparent PNG from both chat and mail. On touch, pinch around an off-center detail, lift one finger, pan to every edge and release without dismissal. On desktop repeat with wheel and mouse. Verify no underlying movement, reset to fit, dismissal at fit and explicit close while enlarged. Check chat thumbnail replacement during zoom and open a mail image immediately afterward: the new image starts at fit. Confirm both paths use the same modal and gesture code.
   For mail also test misleading filenames, a truncated image and a small compressed file with excessive dimensions. The latter two fail safely and another part remains usable.
3. Read an extensionless UTF-8 log labeled `application/octet-stream`, JSON labeled `application/json`, both byte orders of BOM-marked UTF-16, empty text and a long Unicode line. Verify the final character is reachable. HTML containing a script and remote image appears literally, with no execution or network request.
4. Reject binary data labeled `text/plain`, invalid text and a printable PDF renamed `.txt`. Verify a valid text file of exactly 4 MiB opens; one byte more does not. Exercise unknown size, offline, expired authorization, removed part and successful retry after reconnection.

## Deferred

PDF and other rich viewers, additional image formats, OS file handling (open in another app, save, share), permanent offline attachment storage and outbound attachment selection are outside V1. No change to mail body rendering, download limits or authorization is requested.
