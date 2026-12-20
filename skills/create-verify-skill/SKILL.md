---
name: create-verify-skill
description: Generate or reconcile a verification skill for one app.
disable-model-invocation: true
---

# Create a verify skill

## 1. Discover the real workflow

Read repo instructions, scripts, docs, config loaders and existing harnesses. Trace startup and user actions to required services, config, data and effects. Identify the primary surface, other entry points, safe targets and isolation limits. Ask only for unresolved decisions.

Check the documented build and launch before writing, applying the launch and cleanup rules below. Fix authorized blockers or report the failing step and stop. For an irrelevant missing asset only, label temporary scaffolding and include its removal in cleanup.

## 2. Reconcile one copy

Find existing copies and symlinks across the checkout. Update in place or move tracked files with `git mv`. Preserve custom instructions, helpers, map layout and scenarios. Resolve conflicts before replacing anything. Reuse correct relative symlinks.

| App | Real directory | Relative target from each root link |
|---|---|---|
| Repository root | `.agents/skills/verify-<app>` | From `.claude/skills/verify-<app>` use `../../.agents/skills/verify-<app>` |
| Nested | `<app dir>/.claude/skills/verify-<app>` | From both `.agents/skills/verify-<app>` and `.claude/skills/verify-<app>` use `../../<app dir>/.claude/skills/verify-<app>` |

## 3. Write the common recipe

Apply `writing-for-agents` and its `SKILL-MECHANICS.md` while generating. Write a standalone model-invoked `SKILL.md` with YAML `name: verify-<app>` and a short description naming the app, surface and verification trigger. Reference no other skills. Introduce no shared schema or coordinator.

Inline common commands and checks. Link conditional details beside the step with a short trigger and purpose. Make helpers executable and show how to run them.

- **Scope.** Use the map index to select the requested and affected scenarios, plausible regressions and distinct entry points. Expand on related findings. For audits cover every applicable path in scope. Report unrelated issues separately.
- **Launch.** Require only startup dependencies here. Isolate ports, profiles and data. Refuse shared instances or unconfirmed targets. For each command needing injected config, check required keys and target inside the approved runner. Fail closed on missing or unsafe config. Never expose secrets or fall back to ambient values. Include required cold migrations and seeds. Await a launcher that signals readiness or give a usability probe, timeout and failure output. Never use fixed sleeps.
- **Doctor and recheck.** Give a read-only check for ownership, build, readiness and auth as applicable. Run before driving, on trouble and before reuse. Specify rebuild and restart triggers. Reuse only this run's healthy instance. Give each short CLI/TUI drive a fresh PTY or tmux session on the current build. Rerun affected paths after fixes.
- **Drive.** Prefer existing harnesses and stable selectors or commands. Check each selected path's dependencies, data and allowed effects before acting. Fail affected paths on unmet requirements. Report absent optional tools and skip only their checks. Surface errors from installed tools.
- **Proof.** Save minimal action and result evidence per exercised path at a named location outside scratch. When supported, diff deterministic UI snapshots or screenshots against a baseline with matched inputs, viewport and settled state. Prove effects separately by reading the destination or observing traffic, including absence of effects in dry runs and test modes. Internal setters and test endpoints cannot prove user actions. Mock only at existing production boundaries. Claim only paths actually exercised. Report gaps and reasons.
- **Cleanup.** On success, failure or cancellation stop only owned processes by handle, remove run state and retain proof.

## 4. Map features

Index scenarios and entry points. Show when shared behavior requires multiple paths. For a new map, use `features/README.md` and one file per feature. Seed 3–5 leading features where available.

Pair stable scenario IDs and outcomes with every supported entry point. Keep path-specific prerequisites, user actions, exact commands and proof together. Exercise selected entries separately. Note traps such as missing seeds. Fail the affected journey without weakening it. Use headings only where they aid navigation.

For sample routing or drive steps, see the [example index](references/feature-map-example/README.md) and follow only the relevant link.

## 5. Prove the skill

Confirm all discovery links resolve to one `SKILL.md` and all pointers work. Rerun reconciliation on unchanged inputs and expect no diff.

Follow the recipe from launch through doctor, drive, proof and cleanup for one mapped path per distinct execution strategy (setup or driver). Where applicable, omit an optional tool and confirm independent checks still run. Withhold a required dependency and confirm the affected path fails before unsafe work, without fallback. Verify owned resources are gone and evidence survives every attempt. Fix failures and retry.

Report paths, evidence and gaps. Unproven strategies stay drafts. List setup steps supplied by stand-ins as unverified until exercised on the real target.
