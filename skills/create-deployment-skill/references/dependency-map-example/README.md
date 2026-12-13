# Notes dependency map

Notes needs every deployable below at runtime. Read this before deploying Notes: Preflight checks each one in the target environment, and an entry marked `Deploy first: yes` must be healthy at the revision Notes expects before Notes ships.

## Entry contract

Each dependency is an H2 with one paragraph saying what it is and why Notes needs it, followed by these fields in this order:

- `Deploy first`: `yes` when a Notes release can require a newer revision of it, otherwise `no`.
- `Deployed by`: a link to its deployment skill, or who provisions it when it has none.
- `Health`: one read-only command per check, with the output that means healthy.
- `Environments`: one line per environment Notes deploys to, naming where the dependency runs there.

Keep deployment instructions out of the map. They live in the dependency's own skill.

## notes-api

The HTTP service that stores and searches notes. The Notes web app calls it for every read and write, and a web release often depends on an API change shipped with it.

- **Deploy first:** yes.
- **Deployed by:** [`deploy-notes-api`](../../deploy-notes-api/SKILL.md).
- **Health:** `curl -fsS https://<host>/healthz` returns `{"status":"ok"}` and a `revision` equal to the commit Notes was built against.
- **Environments:**
  - `staging`: `https://api.staging.notes.example`, namespace `notes-staging`.
  - `production`: `https://api.notes.example`, namespace `notes`.

## Postgres

The database behind `notes-api`. Notes never connects to it directly, but its migrations ship with `notes-api`, so a failed migration blocks a Notes release.

- **Deploy first:** no.
- **Deployed by:** the platform team's Terraform stack in the `infrastructure` repo. It has no deployment skill; `/create-deployment-skill` can generate one there.
- **Health:** `psql "$NOTES_DATABASE_URL" -c 'select 1'` prints one row.
- **Environments:**
  - `staging`: instance `notes-staging-db`, credentials in the `notes-staging` secret store.
  - `production`: instance `notes-db`, credentials in the `notes` secret store.
