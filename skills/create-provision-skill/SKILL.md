---
name: create-provision-skill
description: "Establish disposable environments with the project's infrastructure and commands. Generate or reconcile a provision skill for safe reuse, isolation and cleanup."
disable-model-invocation: true
---

# Create a provision skill

Define resources in infrastructure as code (IaC). Repository lifecycle commands must work from a normal checkout without skills or their files.

## 1. Reconcile

Run this preflight first and include it in `provision`. On the execution host, run the project CLI (`tofu version` for OpenTofu) via its usual toolchain. Check the project's version constraint. If missing or incompatible, give the exact install or upgrade command and ask permission before running it. Recheck before dependent operations.

Every run, inspect skills, IaC, configuration, scripts, code, tests and linked accessible infrastructure repositories. Trace each resource's definition, consumers, dependencies, locations, permissions, data sources, capacity costs and cleanup. Include exclusive devices, local state and external effects. Record secret locations only.

Reconcile all resources without asking users to select them. Add missing capabilities, fix invalid ones and preserve working implementations. Remove obsolete generated files and unused helpers only after checking callers and outstanding allocations. Preserve recovery and teardown until owners release allocations. Ask only about unresolved decisions.

## 2. Provision

Before changing shared IaC, capture a read-only plan or equivalent for each affected persistent target. Preserve resource addresses or declare moves. Refuse a mismatched target before any write. Obtain authorization for persistent changes, changes to security boundaries or additional expense.

Compose requested resources from shared modules, manifests or templates. Extract inline definitions as needed. Share versions, configuration and health checks. Parameterize identity, access, networking, storage and restart policy where they differ. Isolate each disposable environment's state (dedicated key, workspace or equivalent), locks, credentials and resource identities from all others.

Use native project commands for provisioning, migrations and data preparation. Reuse project configuration and secret handling. Add helpers only for gaps. Enforce target and ownership checks in tooling.

- **Scoped execution.** Acquire dependencies, await readiness, pass configuration to the child and preserve its exit status. Report cleanup failures.
- **Shared or repeated use.** An agent or orchestrator owns each environment. Assign an ID at creation and return connection instructions. Consumers can add resources by ID. Serialize updates per environment, preserving all desired resources. Concurrent requests for one resource must converge. Sequence conflicts or isolate the affected resource. Roll back only partial additions on failure.
- **Status and doctor.** List allocations from Terraform or OpenTofu state or native inventory. Recover ownership by ID after worktree removal. Store only missing nonsecret metadata. Check target, access, version, data and readiness without writes.
- **Teardown (both modes).** Consumers remove their scratch files. On success, failure or cancellation, the owner waits for consumers, verifies authority and destroys only owned resources, including volumes, processes and credentials. Preserve borrowed resources and independent evidence. Retain resources only on explicit request. Never infer abandonment or schedule deletion.
- **State cleanup.** Serialize final teardown against provisioning. Verify through the provider that owned resources are gone and through state that no managed resources remain. Only then remove the environment's dedicated state and local backups using backend-supported operations. Verify removal. Preserve other environments, shared backend infrastructure and retention policies. Never use `state rm` as teardown. On failure or interruption, preserve recovery information, report leftovers and retry by ID.

## 3. Write `provision`

Invoke `writing-for-agents` and read its `SKILL-MECHANICS.md`. Generate one standalone, automatically invoked skill per system. Write it to `.agents/skills/provision/` at repository root. Symlink `.claude/skills/provision` to it with the relative target `../../.agents/skills/provision`, so every harness discovers the one copy. Move a copy found elsewhere into this layout with `git mv`. Confirm `SKILL.md` resolves through the symlink. Prefer one `SKILL.md` with YAML `name: provision` and a model-facing description covering selection, provisioning, reuse, recovery and cleanup.

Infer minimum resources and dependencies from task, acceptance criteria and commands. Tailor this table per project. Apply the first match per operation.

| Condition | Action |
|---|---|
| No dependencies | Skip provisioning. |
| Compatible disposable environment supplied | Reuse it, including mutable state. |
| Concurrent changes cannot invalidate results and access is safe (immutable resource or enforced read-only access) | Use restricted access. |
| Safe isolation available | Provision isolated resources or a stable copy. Prefer scoped execution for single commands, reuse for repeated or shared work. |
| No safe path | Report the gap and continue independent work. Never fall back to shared writes. |

Isolate writes, unknown effects and exclusive access across environments. Choose the fastest, cheapest compatible isolation with reliable cleanup. Default to remote. Use local resources for lightweight work when faster and cheaper. Check capacity before expensive operations. Disable unnecessary external effects and prefer authorized sandboxes.

Choose empty, seeded, sampled or full relevant data. Establish approved read-only sources. Exclude production by default. Allowlist required data, omit credentials and unrelated personal state, and verify relationships and prerequisites. Prefer native branches or clones, then streaming. Remove temporary exports even on failure. Persistent copies require explicit approval and a maintenance policy. Record source revision and acquisition time when available. Rehearse upgrades from the previous schema, data and migration ledger. Never modify the source.

Point to IaC for definitions. Give the read-only status command for allocations. Never duplicate either inventory. Include exact provisioning and cleanup commands, readiness signals and safety constraints tooling cannot enforce. Reserve references for operational knowledge hard to discover in the repository.

## 4. Verify

Run repository commands without the skill for each new, modified or affected capability. Use authorized sources and disposable targets. Fix failures and rerun affected checks.

1. For shared IaC edits, compare persistent plans against baseline. Require no new persistent changes. Never apply to prove parity.
2. Check restricted access without source writes. Verify scoped exit status and cleanup on success, failure and cancellation.
3. Create independent environments A and B. Two consumers concurrently request the same new resource in A. Verify one allocation and a shared marker absent from B and the source. Extend A without losing state. Verify rejection of a mismatched disposable target.
4. Exercise a failed addition. Interrupt a run and recover in a fresh session. Destroy A twice. Verify its resources and dedicated state are gone, B works and unrelated state is intact. Report backend-retained versions. Clean up every attempt, including temporary data and logs.

Record only what passed and when. Report unproven paths, blockers and remaining allocations. Preserve valid proof. An unchanged rerun must leave files unchanged.
