---
name: create-provision-skill
description: Generate or reconcile a provisioning skill for disposable environments.
disable-model-invocation: true
---

# Create a provision skill

## 1. Reconcile

Run this preflight first and include it in `provision`. On the execution host, check the project CLI (`tofu version` for OpenTofu) against version constraints via the usual toolchain. If missing or incompatible, give the exact install or upgrade command, ask before running it and recheck before dependent operations.

Every run, inspect skills, infrastructure as code (IaC), configuration, scripts, code, tests and accessible linked infrastructure repositories. Trace each resource's definition, consumers, dependencies, locations, permissions, sources, capacity, costs and cleanup. Include exclusive devices, local state and external effects. Record secret locations only.

Reconcile all resources. Fill gaps, fix defects and preserve working implementations. Remove obsolete generated files and unused helpers after checking callers and allocations. Preserve recovery and teardown until owners release allocations. Ask only about unresolved decisions.

## 2. Implement independent commands

Before shared IaC edits, capture read-only baseline plans or equivalents per affected persistent target. Preserve addresses or declare moves. Require authorization for persistent changes, security boundary changes or additional expense.

Compose requested IaC resources from shared modules, manifests or templates. Extract inline definitions as needed. Share versions, configuration and health checks. Parameterize differing identities, access, networking, storage and restart policies. Isolate state, locks, credentials and resource identities per environment.

Commands must work from a normal checkout without skills or their files. Reuse native provisioning, migration, data preparation, configuration and secret handling. Fill only tooling gaps. Enforce ownership and reject mismatched targets before writes.

- **Scoped.** Acquire dependencies, await readiness, configure the child, preserve its exit status and report cleanup failures.
- **Repeated or shared.** Assign one owner and ID at creation. Return connection instructions. Serialize consumer updates by ID, preserving desired resources. Concurrent requests for one resource must converge. Sequence conflicts or isolate that resource. Roll back only partial additions on failure.
- **Status and doctor.** List allocations from IaC state or native inventory. Recover ownership by ID after worktree removal. Store only missing nonsecret metadata. Check target, access, version, data and readiness without writes.
- **Teardown (both modes).** Consumers remove scratch files. On success, failure or cancellation, the owner waits for consumers, serializes teardown against provisioning, verifies authority and destroys only owned resources, including volumes, processes and credentials. Preserve borrowed resources and independent evidence. Retention requires explicit request. Never infer abandonment or schedule deletion.
- **State.** Verify the provider reports no owned resources and state lists no managed resources. Only then remove dedicated state and local backups through supported backend operations and verify removal. Preserve other environments, shared infrastructure and retention policies. Never use `state rm` for teardown. On failure or interruption preserve recovery information, report leftovers and retry by ID.

## 3. Write `provision`

Apply `writing-for-agents` and its `SKILL-MECHANICS.md` while generating. Reconcile one standalone model-invoked skill per system in repository-root `.agents/skills/provision/`. Resolve conflicts before moving tracked files with `git mv`. Create or reuse the symlink from `.claude/skills/provision` to `../../.agents/skills/provision`. Verify both paths resolve to the same `SKILL.md`.

Use YAML `name: provision` and a short description covering selection, provisioning, reuse, recovery and cleanup. Reference no other skills. Introduce no shared schema or coordinator.

Prefer one short `SKILL.md`. Keep common decisions inline. For hard-to-discover details, use brief condition → path pointers. Load only matching operation guidance. Give exact setup and cleanup commands, readiness signals and safeguards tooling cannot enforce. Point to IaC and the read-only status command without copying inventories.

Teach the reader to trace each operation through commands and effective configuration. Separate startup, exercised features, authentication, writes, telemetry and tooling. Disable unnecessary external effects. Prefer authorized sandboxes. Apply the first safe choice **per effect**:

1. Skip unless execution or acceptance criteria require the dependency.
2. Use immutable fixtures when sufficient.
3. Reuse compatible supplied disposable resources, including authorized isolated writes.
4. For reads, use enforced read-only access if concurrent changes cannot invalidate results. Otherwise use a supported stable copy.
5. Isolate only mutable, unknown or exclusive effects where supported.
6. Report unsupported effects and continue independent work. Never fall back to shared writes.

Scope single commands. Reuse for repeated or shared work. Minimize time and cost while ensuring compatibility and reliable cleanup. Default to remote unless lightweight work runs faster and cheaper locally. Check capacity before expensive operations.

Choose the smallest dataset (empty, seeded, sampled or full) satisfying required relationships, cardinality and prerequisites. Verify all three. Rehearse upgrades from the previous schema, data and migration ledger.

Copy only from approved read-only sources. Exclude production by default. Allowlist required data, omitting credentials and unrelated personal state. Prefer native branches or clones, then streaming. Record source revision and acquisition time when available. Remove temporary exports even on failure. Persistent copies require explicit approval and a maintenance policy. Never modify sources.

## 4. Verify

Run repository commands without the skill for every new or affected capability using authorized sources and disposable targets. Fix failures and rerun affected checks.

1. Compare shared IaC plans against baseline. Require no new persistent changes. Never apply to prove parity.
2. Verify mixed effects acquire only required dependencies. Check restricted access without source writes. Verify scoped exit status and cleanup on success, failure and cancellation.
3. Create independent environments A and B. Two consumers concurrently request the same new resource in A. Verify one allocation and a shared marker absent from B and the source. Extend A without losing state. Verify mismatched disposable targets are rejected.
4. Exercise failed addition rollback. Interrupt and recover in a fresh session. Destroy A twice. Verify its resources and dedicated state are gone, B works and unrelated state is intact. Report backend-retained versions. Clean up every attempt, including temporary data and logs.

Report dated passes, gaps, blockers and leftovers. Preserve valid proof. Check all pointers and rerun reconciliation on unchanged inputs. Expect no diff.
