# PostgreSQL

This example assumes the Notes project's existing `notes-db` CLI. Substitute the target project's proven commands and omit this paragraph in generated output.

Use the remote development server. The database role can access only its own database. Server settings and role changes require a separate instance and are outside this procedure.

## Create or reuse

Run `notes-db ensure --environment "$ID" --data seeded` for API work. The command returns the database ID after migrations and sample notes are ready. Repeating it preserves edits. For migration rehearsals, use `--data previous` in a fresh environment. It restores the previous release's schema, ledger and sanitized notes before you apply the candidate migration.

Run `notes-db exec --environment "$ID" -- pnpm dev` to supply the connection to the app without saving credentials.

## Status and doctor

Run `notes-db list --mine` to recover the environment ID, database ID and owner. Run `notes-db check --environment "$ID"` before use. It compares the connected database and role with the allocation, checks the migration ledger and reads a note. Stop on mismatch.

## Destroy

The owner runs `notes-db destroy --environment "$ID"`. It checks the registered database ID and owner before dropping the database and its login. Run `notes-db list --mine` and confirm both allocations are gone. If either remains, retry with the same ID.
