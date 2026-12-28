# Markdown reading across refAInery

These are requirements, not a claim of passing software or device tests. Use the five system documents together. Numbers are suffixes under `RF-SYS-` plus the indicated prefix. The [software refinements](document-software.sdoc) mirror all 38 parents, with `RF-SW-MAIL-DOC-001` for the revised mail surfaces. See the [acceptance cases](document-acceptance.sdoc), [software verification cases](document-verification.sdoc), and [remaining trace and evidence gaps](document-trace-audit.md). Review the [baseline inventory](document-source-inventory.md), [wire and storage contract](document-wire-v1.md), and [shared synthetic fixtures and visual reference](../fixtures/document-read/README.md) together.

| Capability | Requirements | Dependencies |
|---|---|---|
| Body semantics, profile and literal submission | [DOC](document-system.sdoc) 001–004, 009 | Inventory body producers and readers |
| Safety, NOC delivery, revision and offline migration | DOC 005–008 | Body semantics; RF-SYS-045 and RF-SYS-071 |
| Shared typography, flow, code and tables | [HELM-DOC](helm-documents.sdoc) 001–006 | Profile; RF-SYS-HELM-002 |
| Compact and full readers, gestures, links and images | HELM-DOC 007–011 | Layout and scoped delivery |
| Reflow and resource limits | HELM-DOC 012–013 | Both reader modes |
| Mail reading and outbound fidelity | [MESS-DOC](mess-documents.sdoc) 001–004, 007 | DOC; revised RF-SYS-MAIL-001 and RF-SW-MAIL-005 |
| Chat bodies, quotes, captions and rich parts | MESS-DOC 005–007 | DOC; existing Matrix artwork and sending contracts |
| Articles, summaries and provider descriptions | [REC-DOC](rec-documents.sdoc) 001–004 | DOC; extend RF-SW-REC-004 and generalize RF-SW-REC-010 |
| Goals, transcripts, tool output and tables | [FLOOR-DOC](floor-documents.sdoc) 001–005 | DOC; preserve RF-SW-FLOOR-043 and RF-SW-FLOOR-096 protections |

## Implementation direction, separate from acceptance

- Vendor a reviewed, pinned MD4C parser and license in HELM. Consume parsing events, not HTML output. Replace the REC-only parser in `source/shared/markdown.h` with shared C layout over existing SDL2 rendering and Core Text, Canvas and Pango backends. Disable raw HTML and enforce action policy separately. Test the same reference document on iOS 6 and WASM.
- Use existing npm libraries rather than building another HTML parser or a cross-repository service. Preferred TypeScript pipeline in REC and MESS: `unified`, `rehype-parse`, source-specific filtering, `rehype-remark`, `remark-gfm` and `remark-stringify`. Limit output to the agreed profile. Pin compatible versions and use common fixture expectations. Conversion is not sanitization. Check TypeScript source discovery in `components.json` and each module's build and test commands.
- REC: revisit `source/feeds.mjs` including fallback identities, literal backticks, article bases and image references. MESS: cover `mail-client.mjs`, `mail-sync.mjs`, `rich-matrix.mjs` and supported chat routes. Update NOC read routes, HELM sync, legacy `mail_bodies`, readers and reply/forward projections together. Keep plain submission, attachment authorization and structured emoji independent of display escaping.
- FLOOR: expose original Markdown and literal pieces without the HTML or flattened `format=text` detour. Check `session-transcript.ts`, `noc-sessions.ts`, cache keys, HELM `noc_sync.c`, timeline and full reader. Do not widen visibility. Include local help, explanatory text and long errors in the reader inventory; never parse the editor or the outgoing review.
- Add implementation and executable test links only after work exists; update `refAInery-helm/docs/SPEC.md` in the HELM implementation worktree, not in this spec-only handoff. Verify cold and warm upgrades and large-document boundaries. No text selection UI, remote email image opt-in, rich composition, syntax highlighting or embedded web reader in this slice.
