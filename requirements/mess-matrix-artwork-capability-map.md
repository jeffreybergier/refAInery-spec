# MESS Matrix artwork capability map

| Capability | Responsibility | Depends on |
|---|---|---|
| [`matrix-artwork-receive`](SPEC-matrix-artwork-receive.md) | Render incoming standalone stickers and inline custom emoji | Existing Matrix timeline and authorized media access |
| [`matrix-artwork-compose`](SPEC-matrix-artwork-compose.md) | Import an owned LINE pack privately, pick an asset, and send it | Existing Matrix send authorization, Matrix image packs, LINE bridge import; receive rendering for the full round trip |

Build order: receive → compose. MESS and NOC use Matrix media references; the LINE bridge owns LINE catalog and entitlement handling.
