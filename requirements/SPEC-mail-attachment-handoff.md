# HELM Mail delta: Open other attachments with the system — V3

Status: approved · Capability: [mail-incoming-content](SPEC-mail-incoming-content.md) · Extends [V1 attachment previews](SPEC-mail-attachment-preview.md), [RF-SW-HELM-006](helm-software.sdoc) and [RF-SW-MAIL-005](mess-mail-daily.sdoc).

## Objective

Selecting an incoming attachment should open it in HELM when HELM has a viewer, and otherwise let the platform handle it. A PDF is an example, not a special case. HELM shall not require a built-in decoder for every file type or promise that another application can open every file.

## One routing decision

After the user selects a part and the authorized download succeeds, shared C shall route the original bytes exactly once. This supersedes V1 and V2 routing, transfer limits and corresponding acceptance criteria. Measure the original MIME-decoded file in bytes before text conversion or image decoding, not base64, dimensions or declared metadata. Limits are inclusive. Mail body, chat media and outgoing mail limits do not change.

| Content | Result |
|---|---|
| Valid JPEG or PNG up to 5 MiB (5,242,880 bytes) | Existing shared chat/mail photo modal, including zoom, pan and Fit. |
| Any V1 text attachment up to 512 KiB (524,288 bytes), including extensionless text, JSON, source code and HTML | Existing literal text reader. Never execute or render markup. |
| Larger images and text, or anything else up to 25 MiB, including PDF, Office documents, archives, other image formats and unknown binary data | Platform handoff below. No extension allowlist for ordinary documents. |

Classify by content, not the sender’s filename or MIME label. A PDF called `invoice.txt` is not text. A UTF-8 log called `data.bin` is text. Do not reject a photo based on pixel count. Bound decoder and texture memory, downsampling as needed while preserving aspect ratio. When safe decoding or display would exceed resources, hand the original image to the platform without refetching. Known corruption, failed requests and transfers exceeding the ceiling remain errors. Apply the same handoff safety rules to large files; never launch scripts or render active markup as a fallback.

## Platform behavior

- **Native Mac:** Use `[[NSWorkspace sharedWorkspace] openURL:fileURL]` with a local file URL to open the default application. Keep Tiger compatibility. If the system declines, explain that the file could not be opened. Do not launch a specific app or use shell commands.
- **iOS:** Use `UIDocumentInteractionController` with a local file URL. First call `presentPreviewAnimated:`. Only if it returns `NO`, call `presentOpenInMenuFromRect:inView:animated:` anchored to the selected attachment. If neither can present, report that no viewer is available. Dismissing a preview or cancelling the menu ends the interaction; do not present another UI. Retain the controller, delegate and file through preview or transfer. Support iOS 5 and 6 without requiring newer sharing or document-picker APIs.
- **Web/WASM:** Offer a browser download with the sanitized filename using an `application/octet-stream` `Blob`, `URL.createObjectURL()` and `HTMLAnchorElement.download`. If the initial gesture cannot authorize a download after asynchronous retrieval, show an explicit **Download** action for the already retrieved bytes. Do not fetch the part twice. Do not navigate away, open a new tab, embed the file, or require Web Share. Report only initiation, not successful saving or opening.

## Boundaries and lifetime

- Inherit V1’s no-prefetch rule, exact account/mailbox/message/part authorization, and forced NOC download disposition. Enforce a 25 MiB (26,214,400 bytes) per-part transfer ceiling end to end, including when metadata is absent or incorrect. No external app receives a NOC URL, credential or local mail database path. No new server endpoint or separate browser workflow.
- Recheck the active profile, message, thread member and selection before presenting or downloading. Ignore stale completions. Leave the reader at the same scroll position and preserve unread state. Cancellation is not a failure and never causes an automatic retry.
- Pass the exact original bytes, not transformed preview data. Sanitize untrusted filenames, preserve useful safe extensions, isolate duplicate names and prevent path traversal or overwrites. On Apple platforms stage in a unique private temporary location, without executable permissions. Preserve platform quarantine protections where available. Do not launch executable code, scripts, installers or shortcuts as documents.
- Keep staged data available long enough for the recipient to read it. On Mac, acceptance by `NSWorkspace` is not proof the recipient has read the file. Clean up abandoned temporary files on subsequent launches; revoke browser object URLs after use or cancellation. Never delete a copy the user saved outside HELM.

## Acceptance criteria

Use disposable fixtures. Record platform results separately; a build alone is not runtime evidence.

1. On all three targets, select a JPEG, a transparent PNG, extensionless text, HTML source and a UTF-8 log named `.bin`. Verify the existing viewers, no handoff and no remote requests from the content.
2. Select a PDF renamed `.txt`, a ZIP and an unfamiliar binary. Verify exactly one scoped download per selection, byte-for-byte handoff, and no built-in PDF or archive handling. Test duplicate names in different thread members and a filename containing path separators.
3. On Mac verify a default-app open and a refused open. On iOS verify successful preview, preview refusal followed by Open In, cancellation, and no compatible app. Check compatibility on legacy iOS. On the web verify the download name and bytes, including the explicit second gesture without another request.
4. Verify no handoff on denial, removal, offline failure, a file over 25 MiB, a corrupt PNG, or a result arriving after Back or a profile switch. Verify safe handling of a disguised executable, cleanup after interruption, and unchanged reader position and read state.

5. Preview a 4032 × 3024 camera JPEG under 5 MiB. Test exact image, text and transfer boundaries and one byte above each. Verify original-byte handoff on preview overflow and image resource exhaustion; exercise a file exceeding 8 MiB and the full 25 MiB through transport. A failed part must not prevent opening the next one.

## Deferred

Web Share, app-specific integrations, built-in rich document viewers, a second external-open action for files HELM already previews, persistent attachment storage, and transfers above 25 MiB are not part of V3.
