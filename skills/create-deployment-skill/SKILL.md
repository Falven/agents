---
name: create-deployment-skill
description: "Generate or update a project-local deployment skill for one app: separate instructions per environment, plus a dependency map of the other deployables it needs. Use for /create-deployment-skill, or to add or change an environment later."
disable-model-invocation: true
---

# Create a deployment skill

Every deployable app needs a scripted way to ship it: check the target, release a known revision, confirm it is live, and roll back. This skill generates that as a project-local skill tailored to the repo, in the project's agent-skills directory: `.claude/skills/deploy-<app>/` in Claude Code, `.agents/skills/deploy-<app>/` in pi and other Agent Skills harnesses. Below, `<skills dir>` means whichever this harness discovers. You write the generator's output for the next agent, not for a human: it will be read cold, mid-task, by an agent that has never deployed the app.

The generated skill has three parts:

- `SKILL.md`: a router. It lists the environments, points at each one's file, and points at the dependency map.
- `environments/<env>.md`: one file per **environment**, each complete on its own. An agent deploying to one environment reads that file and no other.
- `dependencies/README.md`: the **dependency map**.

## 1. Ask which environments

Read `<skills dir>/deploy-<app>/` first, when it exists. Then ask the user one question: which environments should this skill deploy to? Show the environments already set up and the ones the repo suggests (config files, pipeline stages, infrastructure folders), so the user can answer by naming them.

Each named environment is **added** when it has no file and **changed** when it has one. Every environment the user did not name keeps its file byte for byte. Running this skill again with the same answers produces the same files.

## 2. Interview the repo, not the user

For each named environment, answer these from the codebase, the pipeline and the existing infrastructure, and ask the user only what you cannot observe:

- **Target:** where does this environment run? Cloud account, cluster, namespace, region, host, URL. What marks it as this environment and not another?
- **Access:** how does an agent authenticate? The login command, the role or context, and where each secret is read from. Record locations, never values.
- **Release:** how does a revision get there? Prefer the repo's own documented path (pipeline, package script, Makefile, release tool) over a hand-built command. Note what is built, how it is tagged, and which migrations or config changes ride along.
- **Observe:** what proves the release is live? The running revision, a health endpoint, logs, a smoke request.
- **Undo:** how is the previous revision restored, and which steps cannot be undone (a destructive migration, a sent message)?
- **Gate:** what needs the user's go-ahead in this environment? Default: every environment real users touch.

Then answer once for the app: which other deployables must be running for it to work?

## 3. Generate the skill

Write `<skills dir>/deploy-<app>/SKILL.md` with YAML frontmatter (`name: deploy-<app>` and a `description` that names the app, its environments, and when to reach for it; without frontmatter the skill never registers). Its body holds only what every environment shares: one line per environment with a link to its file, a link to the dependency map, and the rule that the agent reads the file for the environment it was asked to deploy, and asks which one when the request names none.

Write `environments/<env>.md` with these sections, each grounded in what the interview actually found (no placeholders left). Repeat a command in two environment files rather than share it: the files stay separate so that a change to one environment cannot alter another.

- **Preflight:** one read-only check that answers "am I pointed at this environment, and is it safe to deploy?" It confirms the account, cluster or context by name, valid credentials, the revision to ship, and that each dependency in the map is healthy here. The agent runs it first, every time, and stops on a mismatch.
- **Deploy:** the exact commands, in order, from a clean checkout to a released revision, including migrations and config. State how to tell each step finished. Mark the step where the gate applies.
- **Confirm:** how to prove the release is live: the running revision matches the one shipped, and the app answers a real request. When the app has a `verify-<app>` skill, point at it for the user-facing proof.
- **Roll back:** the exact commands that restore the previous revision, and the steps that have no undo.
- **Helpers:** any script the skill ships is executable, takes the environment as an explicit argument, and has its invocation shown here.

## 4. Seed the dependency map

Create `<skills dir>/deploy-<app>/dependencies/README.md` in the shape of [`references/dependency-map-example/README.md`](references/dependency-map-example/README.md): one entry per **dependency**, meaning another deployable the app needs at runtime (a service, database, queue, gateway, shared infrastructure stack). Find them from source: connection strings, service clients, infrastructure definitions, compose and chart files.

Each entry answers: what the dependency is, why the app needs it, whether it must be deployed before the app, where it runs in each environment, how to check it is healthy, and how it is deployed. For that last answer, point at its own deployment skill (`deploy-<dependency>`, in this repo or another) and let that skill own the instructions. When it has none, say who or what provisions it, and that `/create-deployment-skill` can generate one.

The map is done when every dependency the source reaches has an entry, and every entry names each environment this skill deploys to.

## 5. Prove the generated skill before handing it over

Run Preflight for every environment you added or changed; it is read-only, so it always runs. Then run one full deploy, confirm and roll-back cycle in the lowest environment, with the user's go-ahead. Fix what fails and rerun.

A generated environment file that was never executed is a draft, not a deliverable. At the top of each environment file, state what was proven and when: `Proven: preflight, deploy, confirm, roll back` or `Proven: preflight only`. Report the same list to the user, so an unproven production path is visible before someone depends on it.
