# Spec delta: Matrix artwork compose

Status: implemented, including the client picker's asset previews and gated import. Verified with send fixtures and live catalog discovery; live import and LINE delivery still await a user-selected pack and conversation.
Capability: `matrix-artwork-compose` in [the capability map](mess-matrix-artwork-capability-map.md).

## Objective and current behavior

Add a picker and explicit rich sends to the plain-text-only increment described in `mess-matrix-send.sdoc`. Reuse the LINE bridge’s owned-pack import and asset mapping rather than implementing a second LINE catalog.

## Success criteria

- Discover and import an owned sticker pack and an owned emoji pack for the configured LINE login through the bridge. Imported packs stay in the configured user’s private Matrix scope and can populate the picker from Matrix pack state. List/import failures are visible and do not disable plain text.
- From an eligible joined room, choose a standalone sticker or insert custom emoji at the cursor in a text draft. An explicit Send emits one `m.sticker` or one formatted `m.room.message` with a plain-text fallback, respectively. Preserve text order, Unicode, exact room targeting and existing send authorization and retry behavior. A pack selection must resolve to a known authorized pack asset server-side.
- Where the bridge recognizes the imported asset, LINE receives a native sticker or inline sticon. Unsupported rooms or an unresolvable selection get an explicit error in MESS; MESS does not silently choose a different send type.
- The client picker lists the room's pack catalog and assets from committed state, previews pack-asset media through the client's bounded worker media pipeline — prefetching only visible rows and caching previews separately from conversation artwork — and marks packs not yet provisioned for the user with a gated import action through the authorized NOC route. Import outcomes (imported, not permitted, unknown) are surfaced and never disable plain-text sending. The MESS parity campaign shipped and fixture-verified this client slice under RF-SW-HELM-013.
- Verify pack scope, send permissions, payload shape, and dispatch with fixtures via `scripts/test-all.mjs`. Verify one sticker and one mixed text/sticon round trip in a user-chosen LINE chat; never send test messages to a live contact automatically.

## Boundaries

No purchases, public pack sharing, arbitrary media uploads, encrypted Matrix sends, or custom reactions. No LINE credentials in NOC/browser. Keep plain-text sending available when pack integration is unavailable. The bridge provisioning routes stay on pod loopback and are called by MESS with the verified Matrix identity. Pack state and media are read only from an invite-only Space joined by that identity and the configured bridge bot.
