# Notes deploy-vs-local decision matrix (example)

Pick the first matching row directly.

| Changed files | Deploy requested | Needs live environment data | Target and action |
|---|---|---|---|
| Any runtime code (`web/`, `api/`, `Dockerfile`) | Yes | Either | **Deploy to `<env>` and confirm live there.** Ask which environment if none was named. Skip local servers. |
| `web/` only | No | Either | **Local dev server -> `staging`** (`pnpm run dev`). Serves local UI against live `staging` API; no deploy. |
| `api/` or `Dockerfile` (with or without `web/`) | No | No (layout, empty/error states, API shape, container boot) | **Local isolated stack** (`pnpm run local`: throwaway config, empty/seed DB, no live credentials). No deploy. |
| `api/` or `Dockerfile` (with or without `web/`) | No | Yes (real accounts, live provider data, production-like state) | **Stop and ask once:** deploy to `<env>` (state disruption cost), or run only non-live paths locally. If the user explicitly forbade deploying, report live-data surfaces as blocked until deploy. |
| None (live inspection) | No | Either | **Use `<env>` as-is.** No deploy, no local server. |

Non-runtime files only (docs, skills, specs, tickets): skip deploy and local startup.

Coverage rule: report any surface the chosen target cannot exercise as **not covered**, never as confirmed (for example: host/reverse-proxy integration on a standalone dev server, or live-account behavior on a credential-free local stack).
