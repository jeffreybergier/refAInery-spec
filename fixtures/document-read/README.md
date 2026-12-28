# Document Read v1 shared synthetic fixtures

These are specification inputs, not production records, implementation code or passing test evidence. Load directly from the sibling SPEC checkout (`../refAInery-spec/fixtures/document-read/`) during local development; implementation owners should agree before duplicating fixture data into independent CI repositories. `example.invalid`, test identities, hashes and credential-scope labels are synthetic. Network and mutation handlers are test doubles; do not contact a real provider.

| File | Use |
|---|---|
| [`common.json`](common.json) | Shared Markdown profile, exact clipboard examples, multilingual cases, layout and gesture expectations. Use `wire.json`'s `localReference` value to pass this exact Markdown through the other readers. |
| [`sources.json`](sources.json) | REC RSS/Atom and future descriptions, MESS MIME alternatives and Matrix/iMessage/LINE inputs, FLOOR authored and literal pieces and terminal frames, local explanatory text. Compare expected semantics rather than all serializer whitespace. |
| [`wire.json`](wire.json) | Exact V1 document values and sample projections, route/selector shapes, owner-bound media and attachment checks, and legacy-to-current warm migration. Exchange objects are labeled examples (`path`, query fields, `result`); do not send the wrapper as the HTTP payload. |
| [`transfer.json`](transfer.json) | Compact deterministic recipes for >256 KiB, exact cap, over cap, nesting and long timelines. Concatenate `prefix`, ASCII repetition, `separator`, and `tail` repeated `repeatTail` times (or once if omitted). `prefixRepeat` is used for the nesting recipe. |
| [`visual-reference.svg`](visual-reference.svg) | Annotated phone timeline and full reader in light and dark theme examples. Shows block hierarchy, a wrapped link, literal editor, independent pans and copy affordance. Use the same logical content on iOS 6 and WASM; differences in font metrics and line count are allowed. |

Contract and scope: [`document-wire-v1.md`](../../requirements/document-wire-v1.md). Traceability and per-case acceptance: [`document-software.sdoc`](../../requirements/document-software.sdoc). Verify both exact JSON values (revision, lengths and profile) and visible semantics. Network-denial and upload/download fixtures remain inert until a synthetic test harness consumes them.
