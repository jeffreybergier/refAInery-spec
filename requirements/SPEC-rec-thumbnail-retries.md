# Spec Delta: REC YouTube thumbnail retries — V1

Status: implemented

## Objective and current behavior

Implement the validated-artwork rule in [RF-SW-MEDIA-REC-006 and 025](rec-media-software.sdoc) without making HELM retry unavailable upstream images. Previously REC published candidate IDs and a client cache miss triggered an upstream request. Keep the [V1 artwork contract](media-wire.md#artwork) and immutable catalog snapshots (RF-SW-MEDIA-REC-007).

## New behavior

- REC owns bounded background fetching for eligible YouTube artwork, independent of connected clients. Reuse valid cached files under their existing IDs. Keep candidates private: new snapshots show `artworkId: null` until validated bytes are stored. Publish success in a new snapshot only if the candidate is still current. Never drop the video or playlist for missing art. `rec.artwork` serves only authorized, cached art; stale reads cannot trigger fetches or reset retries.
- After an image-specific failure, wait 5, then 10, then 15 minutes **between** attempts. The fourth such failure (initial request plus three retries) permanently retires that artwork ID. Persist count, next eligibility, sanitized reason and failure time in REC SQLite. Neither restart, manual or scheduled refresh, nor rediscovery of the same identity resets this state. A different artwork identity gets its own budget.
- Count explicit missing responses (404/410) and completed image responses rejected for invalid raster data or bounds. Preserve the distinction before the provider collapses errors to `unavailable`. Do not infer an image-specific failure from an ambiguous 403, a non-image service error page, 429, 5xx, authentication block, transport failure, interruption or local I/O failure. Defer without spending or clearing the budget. Respect provider-wide blocks and Retry-After; use a bounded cooldown for transient failures without a deadline. Avoid sweeping the queue during a shared outage.

## Success criteria and boundaries

- With a fake clock and isolated storage, verify attempts at 0, 5, 15 and 30 minutes for immediate failures, no early or fifth fetch, and persistence across reopen and refresh. Verify ambiguous failures between attempts preserve the count, provider blocks pause work, and a later success becomes visible without a client trigger.
- Verify upgrade with mixed valid and missing cache entries, multiple readers, stale in-flight results and replacement IDs. Confirm existing cached bytes are not refetched, old snapshots stay consistent and no upstream URLs or private diagnostics reach clients.
- Run `npm test` from `refAInery-rec` and `scripts/test-all.mjs --with-spec` from the umbrella directory. No HELM or NOC protocol changes, video downloads, podcast changes, manual reset UI or changes to catalog refresh timing.
