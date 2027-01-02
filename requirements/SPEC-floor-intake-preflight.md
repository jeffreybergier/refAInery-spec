# FLOOR delta: Reject invalid worker configuration at intake — V1

Status: approved and implemented. See RF-SYS-095 and RF-SYS-089 in [FLOOR system requirements](floor-system.sdoc).

## Objective

Reject a new goal before accepting it if the selected root or any transitively reachable delegate cannot satisfy its required Pi tool, session or model startup contract. An invalid grant such as a retired extension must not appear as an accepted goal that later reports only an interrupted child.

## Current behavior

FLOOR validates the local configuration at startup and resolves reachable models before durable intake. Actual Pi workers verify the session, exact tool list and expected model during launch. A delegate can therefore pass intake and fail startup after its parent has already begun inference.

## Required behavior

- Run a bounded, **prompt-free** preflight for the selected root and its reachable delegate configurations before any new request, run or successful intake receipt becomes durable. Use the same effective tool grants, model and startup checks as actual execution. Do not use a provider completion or give a probe an assignment. Use disposable state, with no recoverable user session or persisted goal transcript.
- Reject the whole submission if any required configuration fails. Identify the affected agent and safe actionable details, such as `gufo-agent: unavailable configured tool gufo_video`. Distinguish a deterministic mismatch from an unavailable startup probe. Do not expose raw subprocess output, credentials, config contents or provider diagnostics, and never silently drop a configured tool.
- Route every intake surface through the same gate. An unrelated, unreachable profile must not block valid work. Preserve existing retry identity: replay of an already accepted matching operation returns its original receipt without revalidating it or creating a second run. Keep the actual worker handshake strict in case configuration or runtime conditions change after admission.

## Acceptance

1. With a valid root and a reachable child whose grant is missing in Pi, submit through the existing intake paths. Return the child's safe configuration error, create no goal or success receipt, and issue zero completion requests. Repeat with a transitive child and a root mismatch.
2. Submit a goal whose root cannot reach the broken profile; it is accepted. Restore the missing tool and verify a fresh retry of the previously rejected operation can be accepted once, while a replay of a previously accepted matching operation still returns its original identity.
3. Exercise a failed or stalled startup probe: it times out within the intake deadline, cleans up its workers and temporaries, and leaves no accepted request. A successful preflight itself creates no persistent session history and triggers no inference.

## Boundaries

This is admission validation, not a health check that proves future inference will succeed. No automatic tool installation, grants edits, retry of blocked goals, or changes to how mid-run provider failures or post-admission drift are handled. Verify with disposable state and a loopback provider fixture; run FLOOR type checks, host tests and umbrella integration checks before release.
