---
name: create-deployment-skill
description: "Generate or update a project-local deployment skill for one app: a deploy-vs-local decision matrix, per-environment runbooks, and a dependency map."
disable-model-invocation: true
---

# Create a deployment skill

Every deployable app needs a deterministic skill that eliminates guesswork: decide whether to deploy or run locally, check the target, release a known revision, confirm it is live, and roll back. Generate this as a project-local skill in `<skills dir>/deploy-<app>/` (`.claude/skills/` in Claude Code, `.agents/skills/` in pi and other Agent Skills harnesses).

Invoke `writing-for-agents` (and its `SKILL-MECHANICS.md`) before writing generated files; write for a cold agent mid-task. Keep each generated skill encapsulated around deployment concerns (deploy-vs-local target selection, preflight, release, live health confirmation, rollback, and runtime dependencies), with no references to or knowledge of separate verification skills.

The generated skill has three parts:

- `SKILL.md`: a router holding the **deploy-vs-local decision matrix**, the environment list with links to each environment file, and a link to the dependency map.
- `environments/<env>.md`: one self-contained runbook per **environment**. An agent deploying to one environment reads that file and no other.
- `dependencies/README.md`: the **dependency map**.

## 1. Ask which environments

Read `<skills dir>/deploy-<app>/` first when it exists. Ask the user one question: which environments should this skill deploy to? Show environments already configured alongside candidates the repo suggests (config files, pipeline stages, infrastructure folders) so the user can answer by naming them.

Done when the user names the target environments. Each named environment is **added** when it has no file and **changed** when it has one; every unnamed environment keeps its file byte for byte. Running this skill again with the same answers produces the same files.

## 2. Interview the repo, not the user

Inspect the codebase, scripts, pipelines, and existing infrastructure directly; ask the user only what you cannot observe.

For each named environment, establish:

- **Target:** where it runs (cloud account, cluster, namespace, region, host, URL) and the invariant that marks it as this environment and not another.
- **Access:** how an agent authenticates (login command, role or context, and where each secret is read from). Record locations only, never values.
- **Release:** how a revision ships. Prefer the repo's own documented path (pipeline, package script, Makefile, release tool) over a hand-built command. Record what is built, how revisions are tagged or pinned, and which migrations or config changes ride along.
- **Blast radius:** what a deploy disrupts (restarts, dropped in-flight requests, session/cache resets) and whether the agent's own runtime depends on the service being replaced (requiring a detached worker).
- **Observe:** what proves the release is live (running revision or image ID, health endpoint, logs, smoke request).
- **Undo:** how the previous revision is restored, and which steps have no undo (destructive migrations, sent messages, external state mutations).
- **Gate:** what requires the user's go-ahead in this environment (default: every environment shared with or serving real users).

Once for the app, establish:

- **Runtime layers vs non-runtime files:** which paths ship in the deploy artifact (frontend, API/plugin, host shell, Dockerfile/infra) versus non-runtime files (docs, skills, specs, tickets).
- **Local and hybrid execution paths:** what can run locally without deploying (such as a local frontend dev server proxied to a live environment, or a local isolated build/container with throwaway config and empty/seed state). Identify live credentials or rotating tokens (such as OAuth logins) that cannot safely be copied into a local instance.
- **Local gaps:** if a local proxy or credential-free local container path is broken or missing (for example, a dev server pointed at a remote host's loopback, or no local container script), propose fixing or adding it to the user before treating every change as deploy-only.
- **Dependencies:** which other deployables must be running for the app to work at runtime.

Done when every item above is grounded in observed repo facts or explicit user answers, with no placeholders remaining.

## 3. Generate the skill

### Router: `<skills dir>/deploy-<app>/SKILL.md`

Write YAML frontmatter (`name: deploy-<app>` and a model-facing `description` that front-loads the app, its environments, and its distinct trigger branches; omit `disable-model-invocation`). Keep the body strictly to what every environment shares:

- **Deploy-vs-local decision matrix:** a compact, first-match-wins table giving intelligent defaults from context (changed files, whether a deploy was requested, and whether live environment data is needed) in the shape of [`references/decision-matrix-example.md`](references/decision-matrix-example.md). Tailor rows to the app's real layers and local paths: cover deploying when requested, a local dev server proxied to a live environment for locally runnable layers when no deploy was requested, a local isolated build/container (throwaway config, no live credentials) for backend/container changes that do not need live data, stopping to ask once when live data is needed and no deploy was requested (respecting explicit do-not-deploy instructions), using a live environment as-is when nothing changed, and skipping deploy and local startup for non-runtime-only changes. State the coverage rule: any non-deploy path reports surfaces it cannot exercise as **not covered**, never as confirmed. Supply the minimum context needed to make the choice mechanical.
- **Environments:** one line per environment linking to `environments/<env>.md`, plus the routing rule (read only the target environment's file; default directly when only one environment exists, and ask when multiple exist and none is named).
- **Dependencies:** a link to `dependencies/README.md`.

### Environment runbooks: `environments/<env>.md`

Repeat commands across environment files rather than sharing fragments so editing one environment cannot alter another. Include these sections, grounded in what the interview found:

- **Preflight:** one read-only check that answers "am I pointed at this environment, and is it safe to deploy?" Confirm account/cluster/host by name, valid credentials, the revision to ship, and health of every dependency in the map (ordered from network/host inward when helpful so failures pinpoint the exact broken layer). Run it first every time, and stop on any mismatch.
- **Deploy:** exact commands in order from clean checkout to live revision, including migrations and config. State the completion signal for each step, the gate rule (a user request to deploy is the go-ahead; ask before deploying when none was requested), blast-radius costs to report, and detached execution when the agent's own runtime depends on the service.
- **Confirm:** exact proof that the shipped revision is running and answers a real request.
- **When it fails / Roll back:** failure triage (fix the first failing layer first), exact rollback commands that restore the previous revision, and steps that have no undo.
- **Helpers:** any script the skill ships or relies on is executable, takes the environment as an explicit argument, and has its invocation shown here.

Done when the router, every named environment file, and any user-approved local scripts/config exist with zero placeholders and remain self-contained around deployment concerns.

## 4. Seed the dependency map

Create `<skills dir>/deploy-<app>/dependencies/README.md` in the shape of [`references/dependency-map-example/README.md`](references/dependency-map-example/README.md): one entry per **dependency**, meaning another deployable the app needs at runtime (a service, database, queue, gateway, shared infrastructure stack). Find them from source: connection strings, service clients, infrastructure definitions, compose and chart files.

Each entry answers: what the dependency is, why the app needs it, whether it must be deployed before the app, where it runs in each environment, how to check it is healthy, and how it is deployed. For that last answer, point at its own deployment skill (`deploy-<dependency>`, in this repo or another) and let that skill own the instructions. When it has none, say who or what provisions it, and that `/create-deployment-skill` can generate one.

Done when every runtime dependency the source reaches has an entry, and every entry names each environment this skill deploys to.

## 5. Prove the generated skill before handing it over

1. Run **Preflight** for every environment you added or changed (read-only; always runs).
2. Run any non-destructive **local dev or local container** command named in the decision matrix to confirm it builds, starts, proxies or answers, and stops cleanly without touching live environments.
3. Run one full **deploy, confirm, and roll-back** cycle in the lowest environment with the user's go-ahead. Fix what fails and rerun.

A generated environment file that was never executed is a draft, not a deliverable. At the top of each `environments/<env>.md`, state what was proven and when: `Proven: preflight, deploy, confirm, roll back (YYYY-MM-DD)` or `Proven: preflight only (YYYY-MM-DD)`. Report the same list, along with any local paths proven, to the user so any unproven path is visible before someone depends on it.
