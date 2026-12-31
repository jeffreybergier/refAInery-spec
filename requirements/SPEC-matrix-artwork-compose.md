# Spec delta: Matrix artwork compose

Status: automatic provisioning and background sync are implemented. Isolated fixtures verify bridge recovery, authorized account-scoped reads, and iOS and web prefetch from Home with offline picker access. The existing explicit rich-send path is fixture-tested; no live message is required to verify pack sync.
Capability: `matrix-artwork-compose` in [the capability map](mess-matrix-artwork-capability-map.md).

## Objective and current behavior

Make the entire owned LINE sticker and emoji library available in the existing picker on iOS and web, without importing packs one at a time. Reuse the LINE bridge’s owned-pack inventory, import, and asset mapping rather than implementing a second LINE catalog. Automatic provisioning does not change the explicit rich-send flow.

## Success criteria

- MESS automatically discovers and imports all already-owned and newly acquired sticker and emoji packs for the configured LINE login, independently of any HELM session (`RF-SW-MESS-020`). Work is resumable, with bounded concurrency, backoff, and reconciliation after an uncertain bridge result. One pack failure must not prevent other packs from importing. Imported packs stay in the configured user’s private Matrix scope.
- For other writable, unencrypted Matrix destinations (including iMessage and SMS/MMS bridges), advertise image delivery. Send either one sticker or one emoji without an offset, with empty text, as one `m.room.message` of type `m.image` referencing the authorized original MXC media. No re-encoding, external uploads or automatic retries as a different format. Reject inline selections there and reject unverified LINE lookalikes. Check both formats, duplicate operations and wrong-mode rejection with a Matrix fixture. Recipient animation and MMS support depend on the bridge.
- From a verified LINE room, choose a standalone sticker or insert custom emoji in a text draft. An explicit Send emits one `m.sticker` or one formatted `m.room.message` with a plain-text fallback, respectively. Preserve text order, Unicode, exact room targeting and existing send authorization and retry behavior. A pack selection must resolve to a known authorized pack asset server-side.
- Where the bridge recognizes the imported asset, LINE receives a native sticker or inline sticon. Unsupported rooms or an unresolvable selection get an explicit error in MESS; MESS does not silently choose a different send type.
- Both HELM clients sync authorized pack manifests and artwork through the bounded worker pipeline while connected, even with Home open (`RF-SW-HELM-013`). The picker reads committed state; an already synced pack works offline. Preserve the separation between pack and conversation artwork caches. Pending, retrying, or unavailable packs are not ready to use, and pack failures do not disable plain text.
- Test private provisioning, inventory changes, interruption and restart, duplicate prevention, NOC authorization, and explicit send payloads with isolated fixtures: from the umbrella checkout, run `MEDIA_FIXTURE_REC="$PWD/refAInery-rec" scripts/test-all.mjs --with-spec` and `make -C refAInery-helm -j4 test analyze`. Verify background sync and offline picker access on both iOS and web with an isolated NOC fixture (`RF-SWT-HELM-005`). Do not send test messages to live contacts automatically.

## Boundaries

No purchases, public pack sharing, arbitrary media uploads, encrypted Matrix sends, or custom reactions. No LINE credentials in NOC/browser. Keep plain-text sending available when pack integration is unavailable. The bridge provisioning routes stay on pod loopback and are called by MESS with the verified Matrix identity. Pack state and media are read only from an invite-only Space joined by that identity and the configured bridge bot.
