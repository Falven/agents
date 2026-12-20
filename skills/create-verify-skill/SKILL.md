---
name: create-verify-skill
description: "Generate a project-local verification skill for one app: launch, doctor, drive, evidence and cleanup sections, and a feature map."
disable-model-invocation: true
---

# Create a verify skill

Every serious project needs a scripted way to drive the real app and prove behavior: launch it, exercise a feature the way a user would, and capture evidence. This skill generates that as a project-local skill tailored to the repo, scoped to the app it verifies. You write the generator's output for the next agent, not for a human: it will be read cold, mid-task, by an agent that has never seen the app.

## 1. Interview the repo, not the user

Answer these from the codebase and only ask the user what you cannot observe:

- **Surface:** what does a user actually touch? A web UI, a CLI/TUI, a desktop app, an API, a mobile app, a library? A repo can have several; pick the primary one and note the rest.
- **Run:** how does the app start locally? Prefer the repo's own documented dev command (package scripts, Makefile, README quickstart). Note ports, env vars, seed data, auth.
- **Drive:** how can an agent interact with it programmatically? Existing harnesses first — Playwright/Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port. Only then pick a generic recipe: browser/CDP for web and Electron, a tmux/PTY harness for CLI/TUI, plain HTTP for services.
- **Observe:** what evidence can be captured? Screenshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill: refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout doesn't build or start as-is, fix that first (or report it precisely) before generating; a skill written against a broken base teaches wrong steps. When an irrelevant missing asset blocks startup (a static dir the API never serves, a sample config), the generated skill may create it, clearly marked as verification scaffolding, and remove it in cleanup.

## 2. Generate the skill

Place the skill by where the app lives. Below, `<skills dir>` is the directory holding the real files. Every harness discovers that one copy through relative symlinks.

| App location | `<skills dir>` | Symlinks to `<skills dir>/verify-<app>` |
|---|---|---|
| App directory inside a monorepo, such as `apps/<app>/` | `<app dir>/.claude/skills/` | Repository root `.agents/skills/verify-<app>` and `.claude/skills/verify-<app>`, each with the target `../../<app dir>/.claude/skills/verify-<app>` |
| Repository root | `.agents/skills/` | `.claude/skills/verify-<app>` with the target `../../.agents/skills/verify-<app>` |

Move a copy found elsewhere into this layout with `git mv`. Confirm `SKILL.md` resolves through every symlink.

Write `<skills dir>/verify-<app>/SKILL.md` with YAML frontmatter (`name: verify-<app>` and a `description` that names the app, the surface, and when to reach for it — without frontmatter the skill never registers) and these sections, each grounded in what the interview actually found (no placeholders left):

- **Scope** — Teach the verifier to select mapped scenarios and entry points affected by the change, including plausible regressions and any checks the user requests. Expand coverage when a finding suggests a related regression. Report unrelated issues separately. For a comprehensive audit, cover every applicable scenario and entry point in the requested scope.
- **Launch** — Give the exact command and a readiness signal that proves the app is usable, including migrations and seed data on a cold start. Await a launcher that returns when ready. For a long-running process, wait for the signal with a timeout and surface startup failures. Never substitute a fixed sleep for readiness.
- **Rechecks** — Explain when the run can reuse its own healthy instance and what changes require a rebuild or restart. Rerun the affected checks after a fix. For short-lived CLIs and TUIs, reuse the current build but start each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check that answers "is this instance worth driving?" — process up, right version/build, port owned by us, auth valid. An agent runs this first whenever anything looks off.
- **Drive:** the harness recipe with real selectors/commands from this repo, not examples. Prefer stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence** — Specify where to save proof of each claim. Capture the real user action and resulting state, using the fewest artifacts that show both. Independently verify side effects such as writes or sent messages. Internal setters and test-only endpoints cannot prove a user path. Use mocks only at existing production boundaries. For dry runs and test modes, observe files, network activity or git refs to establish what was actually skipped.
- **Cleanup:** how to tear down instances the run created. Never kill by process name; kill what you started. Cleanup removes instances and scratch state, never the evidence: proof artifacts survive the teardown, in a location the skill names.
- **Helpers:** any script the skill ships is executable and its invocation is shown in the skill body. A helper the reader has to reverse-engineer is not a helper.

## 3. Seed the feature map

Create `<skills dir>/verify-<app>/features/README.md` plus one file per user-facing feature you can identify (aim for the top 3-5 to start, from routes, commands, menus, or docs). Follow the shape in [`references/feature-map-example/`](references/feature-map-example/), with a README index and one file per feature. Each file answers, from the user's point of view: what the feature is, how to reach it, how to drive it with the harness, and what observable end state proves it works. The four H2s are `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`. If the seed data lacks a precondition that a journey needs, the journey reports a failure and the reason goes in that feature's `Gotchas`. Never weaken the journey to make it pass.

List all supported entry points. In the index, show how to choose scenarios for a narrow change and when shared behavior requires checking multiple paths. Claim coverage only for paths actually exercised.

## 4. Prove the generated skill before handing it over

Run its own instructions end to end once: launch, doctor, drive ONE mapped feature (one is enough; the map exists so later runs can cover the rest), capture evidence, clean up. After cleanup, confirm the evidence still exists at the named location — a cleanup that eats the proof fails this step. Fix what fails, and run the generated cleanup after every failed iteration too, so broken attempts don't strand processes and ports. A generated skill that was never executed is a draft, not a deliverable. If you proved it in a stand-in for the real target (a container in place of a fresh VM, a local stack in place of a remote one), list every setup step the stand-in did that the target will not. Those steps stay unverified until a run on the real target covers them.

## 5. Offer the maintenance loop

Point the user at `/maintain-verification-skill` for keeping the map honest as the app changes. Suggest a cadence only if they ask.
