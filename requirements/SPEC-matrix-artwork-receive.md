# Spec delta: Matrix artwork receive

Status: implemented
Capability: `matrix-artwork-receive` in [the capability map](mess-matrix-artwork-capability-map.md).

## Objective and current behavior

Extend `mess-matrix-rich.sdoc` toward the ordered content model in `mess-system.sdoc`. Today MESS treats a sticker as on-demand attachment media and projects formatted text to its `body` fallback only.

## Success criteria

- Show available standalone stickers directly in the timeline, with an accessible fallback if media is unavailable. Retain download and other media behavior.
- Preserve the order of text and custom emoji, including repeated emoji and valid edits. Retain readable plain-text fallback for unsupported markup and unavailable assets. Redacted or encrypted events do not expose assets.
- Render only structured text and emoji parts in NOC, never raw Matrix HTML. Request inline media by visible room, event and bounded part index; MESS derives the `mxc://` reference from that event and downloads it through authenticated Synapse. NOC serves only passive image MIME types for inline use. Maintain existing limits and authorization checks.
- Verify with MESS and NOC fixtures: valid sticker and ordered inline emoji, missing media, non-Matrix sources, invalid indices, oversize responses, and unauthorized requests. Run `scripts/test-all.mjs` from the umbrella checkout. The MESS parity campaign additionally proved the client render slice on-device — inline emoji thumbnails, standalone stickers and denied-media text degradation in the SDL client — under RF-SW-HELM-005.

## Boundaries

Never fetch LINE or other arbitrary URLs from message markup, expose credentials, or add general HTML rendering. No encrypted media or custom reactions in this increment.
