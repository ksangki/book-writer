---
name: harness-evolution
description: Apply the recursive harness-improvement loop to verified writing workflow failures. Use when asked to improve the harness or to turn a recorded repeated/severe defect into a tested harness change.
---

# Harness Evolution

Read `docs/harness-improvement-loop.md`, the relevant observation log, and recent entries in `docs/harness-improvement-log.md`.

## Procedure

1. Confirm expected behavior, actual behavior, and evidence. Reproduce the defect when practical.
2. Decide whether it is book-specific, a one-off preference, or a reusable harness defect. Do not promote book-specific content.
3. Trace the cause to one narrow layer: project instructions, skill, orchestration, tool, memory, or verification.
4. State the least invasive fix and at least one alternative considered. If evidence does not distinguish them, stop at a proposed experiment.
5. Make the patch in a harness-only branch based on current `main`. Preserve unrelated user files and changes.
6. Verify the reported failure and the nearest unaffected path. For scripts, run syntax/help checks and a small reproducible case; for prose-only changes, inspect cross-file references and matching acceptance criteria.
7. Obtain independent review. If review finds a miss, treat it as new evidence and repeat the cycle.
8. Only after checks pass, append the rationale and evidence to `docs/harness-improvement-log.md`, update `VERSION`, `CLAUDE.md`, and `README.md`, and report untested limits.

## Promotion rules

- A repeated defect in two independent tasks or a single severe defect can qualify.
- A successful local patch is not automatically a GitHub PR or merge. Publish only on explicit user request.
- If a test cannot run, describe the blocker and keep the change marked unverified.
- Never edit the model choice to mask a harness defect.
