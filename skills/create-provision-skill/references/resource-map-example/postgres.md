# PostgreSQL

This example assumes the Notes repository supplies `notes-db`. Replace these examples with proven project commands and omit this paragraph in generated output.

Run from the repository root. Each disposable database has a restricted login on the remote development server. Server settings and role changes require a separate instance, which Notes does not provide.

## Inspect current data

Run `notes-db inspect --target dev -- pnpm notes:counts`. The command verifies the read-only role before printing counts. Counts can change during the run. For repeatable results, use a disposable copy.

## Run one command

Run `notes-db with --data seeded -- pnpm test:api`. It waits for sample notes, supplies the connection, runs the tests and removes the database and login. Check the reported ID is absent from `notes-db list --mine` even if tests fail.

## Reuse or extend

For iterative work, run `notes-db ensure --data seeded`. Save the returned environment ID as `ID`. With a supplied environment, use `notes-db ensure --environment "$ID" --data seeded` to add the database or reuse it without resetting edits.

For an upgrade, start fresh with `notes-db ensure --data previous`. Set `ID` to the new ID. Check the previous release's schema, migration ledger and sanitized notes before running `notes-db exec --environment "$ID" -- pnpm db:migrate`.

## Inspect and release

Recover the ID and owner with `notes-db list --mine`. Run `notes-db check --environment "$ID"` before use. It checks the connected database and role against the allocation, validates the ledger and reads a note. Stop on mismatch.

Only the owner runs `notes-db destroy --environment "$ID"` after the last consumer finishes. Confirm the database and login are absent from `notes-db list --mine`. Retry with the same ID if either remains.
