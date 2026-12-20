---
name: create-deploy-skill
description: "Generate or update a project-local deployment skill for one app: a deploy-vs-local decision matrix, per-environment runbooks, and a dependency map."
disable-model-invocation: true
---

# Create a deploy skill

Generate a deterministic project-local skill for one app in `<skills dir>/deploy-<app>/`. `<skills dir>` is `.agents/skills/` at the repository root, including in a monorepo. Symlink `.claude/skills/deploy-<app>` to it with the relative target `../../.agents/skills/deploy-<app>`, so every harness discovers the one copy. Move a copy found elsewhere into this layout with `git mv`.

Invoke `writing-for-agents` and read its `SKILL-MECHANICS.md` before writing generated files. Write for a cold agent mid-task. Limit the generated skill to deploy-vs-local selection, preflight, releasing a known revision, live health confirmation, rollback and runtime dependencies, with no references to or knowledge of separate verification skills.

## 1. Select environments

Read `<skills dir>/deploy-<app>/` first when it exists. Show configured environments alongside candidates from configuration, pipeline stages and infrastructure folders. Ask only “Which environments should this skill deploy to?”

Proceed once the user names the targets. Add missing runbooks and update existing ones for those targets only. Preserve every unnamed environment file byte for byte. Running this skill again with the same answers produces the same files.

## 2. Inspect the project

Inspect code, scripts, pipelines and infrastructure. Ask only what you cannot observe. Establish the following for each named environment.

- **Target** — applicable cloud account, cluster, namespace, region, host and URL, plus the invariant that uniquely identifies this environment.
- **Access** — login command, role or context and source of each secret. Record locations only, never values.
- **Release** — prefer the project's documented pipeline, package script, Makefile or release tool. Record build outputs, revision tags or pins, migrations and configuration changes.
- **Blast radius** — restarts, dropped in-flight requests, session or cache resets. If the agent's runtime depends on the service being replaced, require a detached worker.
- **Observe** — how to prove the release is live (running revision or image ID, health endpoint, logs, smoke request).
- **Undo** — how to restore the previous revision and which effects persist, including destructive migrations, sent messages and external mutations.
- **Gate** — identify actions requiring user approval. Default to requiring approval for every environment shared with or serving real users.

Inspect these once per app.

- Paths shipped in each runtime layer (frontend, API, plugin, host shell, Dockerfile, infrastructure) and non-runtime paths (docs, skills, specs, tickets).
- Local and hybrid options, including a local frontend proxied to a live API and isolated builds with throwaway configuration and empty or seeded state. Identify live credentials and rotating tokens (such as OAuth logins) unsafe to copy locally.
- Missing or broken local proxies and credential-free container paths, such as a dev server targeting a remote host's loopback or a missing local container script. Propose a fix or addition to the user before treating every change as deploy-only.
- Every deployable required at runtime.

Proceed when repository evidence or explicit user answers support every item.

## 3. Generate the skill

### Router — `<skills dir>/deploy-<app>/SKILL.md`

Give `SKILL.md` the YAML field `name: deploy-<app>`. Front-load the app, environments and distinct triggers in the model-facing `description`. Omit `disable-model-invocation`. Include only these shared instructions.

- **Deploy-vs-local decision matrix** — adapt [`references/decision-matrix-example.md`](references/decision-matrix-example.md) to the app's actual layers and local paths. Use a compact, first-match-wins table keyed by changed files, deploy request and live-data needs. Give only the context needed to choose deterministically.
- **Environments** — link each `environments/<env>.md` on its own line. Read only the target runbook. Default to the sole environment. Ask when multiple exist and none was named.
- **Dependencies** — link `dependencies/README.md`.

Include these cases in the matrix.

- Runtime change and explicit deploy request — deploy and confirm live. Skip local startup.
- Only locally runnable layers supported by the proxy changed, no deploy requested — proxy the local dev server to the live environment.
- Backend or container changes, no deploy requested, no live data needed — run an isolated local build or container with throwaway config and no live credentials.
- Live data needed beyond local coverage, no deploy requested — stop and ask once whether to deploy or limit coverage. If deployment is explicitly forbidden, report live-only surfaces as blocked instead.
- Unchanged live inspection — use the environment as-is.
- Non-runtime changes only — skip deployment and local startup.

For every non-deploy path, report surfaces it cannot exercise as **not covered**, never as confirmed. Include this rule in the router.

### Runbooks — `environments/<env>.md`

Make each runbook self-contained. Repeat commands across files so editing one environment cannot alter another. Include these sections.

- **Preflight** — one read-only check that confirms the account, cluster or host by name, valid credentials, the revision to ship and the health of every mapped dependency. Check from network and host inward when useful. Run it first every time, and stop on any mismatch.
- **Deploy** — exact commands in order from clean checkout to live revision, including migrations and config. State the completion signal for each step, the gate rule (a user request to deploy is the go-ahead; ask before deploying when none was requested), blast-radius costs to report, and detached execution when the agent's own runtime depends on the service.
- **Confirm** — exact proof that the shipped revision is running and answers a real request.
- **When it fails / Roll back** — fix the first failing layer first. Give exact commands to restore the previous revision and name irreversible steps.
- **Helpers** — show each script's invocation. Every supplied or required script must be executable and take the environment as an explicit argument.

Check that the router, each named runbook and any user-approved local scripts or configuration exist without placeholders, and that `.claude/skills/deploy-<app>/SKILL.md` resolves through the symlink.

## 4. Seed the dependency map

Write `<skills dir>/deploy-<app>/dependencies/README.md` following [`references/dependency-map-example/README.md`](references/dependency-map-example/README.md). Trace connection strings, service clients, infrastructure definitions, Compose files and charts. Include every runtime service, database, queue, gateway and shared stack the source reaches.

Give each dependency one entry. Describe what it is, why the app needs it, whether it must deploy first, where it runs in every environment and how to check its health. Link its own `deploy-<dependency>` skill in this or another repository for deployment instructions. Keep those instructions out of the map. If no skill exists, name the provisioner and mention that `/create-deploy-skill` can generate one.

## 5. Prove the generated skill before handing it over

1. Run **Preflight** for every environment you added or changed (read-only; always runs).
2. Run any non-destructive **local dev or local container** command named in the decision matrix to confirm it builds, starts, proxies or answers, and stops cleanly without touching live environments.
3. Run one full **deploy, confirm, and roll-back** cycle in the lowest environment with the user's go-ahead. Fix what fails and rerun.

A generated environment file that was never executed is a draft, not a deliverable. At the top of each `environments/<env>.md`, state what was proven and when: `Proven: preflight, deploy, confirm, roll back (YYYY-MM-DD)` or `Proven: preflight only (YYYY-MM-DD)`. Report the same list, along with any local paths proven, to the user so any unproven path is visible before someone depends on it.
