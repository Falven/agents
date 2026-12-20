---
name: create-provision-skill
description: "Establish disposable environments with the project's infrastructure and commands. Generate or reconcile a provision skill for safe reuse, isolation and cleanup."
disable-model-invocation: true
---

# Create a provision skill

Make provisioning work from a normal checkout with no agent skills installed. Put resource definitions in the project's infrastructure as code (IaC), lifecycle operations in repository commands, and selection rules and usage in `provision`.

## 1. Discover and reconcile

Check prerequisites up front and include the same preflight in `provision`. On the execution host, run the project's CLI through its usual toolchain (`tofu version` for OpenTofu). Check the project's version constraint. If missing or incompatible, give the exact install or upgrade command and ask permission before running it. Recheck before dependent operations.

On every invocation, inspect existing skills, IaC, configuration, scripts, application code and tests. Follow references to accessible infrastructure repositories. Trace each resource to its definition, consumers, dependencies, locations, permissions, data sources, capacity costs and cleanup requirements. Include exclusive devices, local state and external effects. Record secret locations only.

Reconcile the entire system without asking the user to select resources. Add missing capabilities, repair invalid ones and preserve working implementations. Remove obsolete generated files and unused helpers only after checking callers and outstanding allocations. Keep recovery and teardown available until owners release them. Ask only about unresolved decisions.

## 2. Establish disposable provisioning

Reuse native tooling. Extract inline definitions when needed to share them. Compose the requested subset from the same modules, manifests or templates. Share versions, configuration and health checks. Parameterize intentional differences such as identity, access, networking, storage and restart policy. Keep migrations and data preparation in project commands.

Before changing shared IaC, capture a read-only plan or equivalent for each affected persistent target. Preserve resource addresses or declare moves. Give each disposable environment a dedicated state key, workspace or equivalent. Isolate locks, credentials and resource identities from persistent targets and other environments. Refuse a mismatched target before any write. Obtain authorization for persistent changes, changes to security boundaries or additional expense.

Expose exact commands in the project's usual tooling. Add helpers there only for missing behavior. Enforce target and ownership checks in tooling. Use native configuration and secret handling. Never require a file from the skill directory to run these commands.

- **One command.** Prefer scoped execution. Acquire dependencies, wait for readiness, pass configuration to the child and preserve its exit status. Release owned resources on success, failure or cancellation. Report cleanup failures.
- **Repeated or shared use.** Assign an ID on creation. Return connection instructions and extend by ID. An individual or orchestrator can own it. Consumers can add resources. Sequence conflicting operations or isolate just the affected resource. Serialize updates to the same environment and preserve its full desired resource set. Concurrent requests for one resource must converge. Roll back only partial additions on failure.
- **Status and doctor.** List managed allocations from the environment's Terraform or OpenTofu state, or the equivalent native inventory. Recover ownership by ID, even after worktree removal. Store only missing nonsecret metadata. Check the actual target, access, version, data and readiness read-only.
- **Destroy.** Consumers remove their scratch files. On success, failure or cancellation, the owner waits for consumers, verifies authority and destroys only owned resources, including volumes, processes and credentials. Preserve borrowed resources and independent evidence. Retain resources only on explicit request. Never infer abandonment or schedule deletion.
- **State cleanup.** Serialize final teardown against provisioning. Verify through the provider that owned resources are gone and through state that no managed resources remain. Only then remove the environment's dedicated state and local backups using backend-supported operations. Verify removal. Preserve other environments, shared backend infrastructure and retention policies. Never use `state rm` as teardown. On failure or interruption, preserve recovery information, report leftovers and retry by ID.

## 3. Write the provision skill

Invoke `writing-for-agents` and read its `SKILL-MECHANICS.md`. Generate one skill per system, usually at the repository root in `.claude/skills/provision/` for Claude Code or `.agents/skills/provision/` for other Agent Skills harnesses. Give `SKILL.md` the YAML field `name: provision` and a model-facing description covering selection, provisioning, reuse, recovery and cleanup. Enable automatic invocation. Keep it independent of other skills.

Infer the minimum resources and dependencies from the task, acceptance criteria and commands. Generate a project-specific decision table. Apply the first matching row per operation.

| Condition | Action |
|---|---|
| No dependency needed | Skip provisioning. |
| Compatible disposable environment supplied | Reuse it, including its mutable state. |
| Existing resource is immutable or access is enforceably read-only, and concurrent changes cannot invalidate results | Use it with restricted access. |
| Safe isolation available | Provision isolated resources or a stable copy. Prefer scoped execution for one command and reuse for repeated or shared work. |
| No safe path | Report the gap and continue independent work. Never fall back to shared writes. |

Isolate writes, unknown effects and exclusive access between independent environments. Choose the fastest, cheapest isolation that supports the operation and reliable cleanup. Default to remote. Use local resources for lightweight work when faster and cheaper. Check capacity before expensive operations. Disable unnecessary external effects and prefer authorized sandboxes.

Choose empty, seeded, sampled or full relevant data. Establish approved read-only sources. Exclude production by default. Allowlist required data, omit credentials and unrelated personal state, and verify relationships and prerequisites. Prefer native branches or clones, then streaming. Remove temporary exports even on failure. Persistent copies require explicit approval and a maintenance policy. Record source revision and acquisition time when available. Rehearse upgrades from the previous schema, data and migration ledger. Never modify the source.

Default to a single `SKILL.md`. Point to the project's IaC to discover available resources and give the read-only status command for current allocations. Never duplicate either inventory. Include exact provisioning and cleanup commands, readiness signals and safety constraints the tooling cannot enforce. Add a reference only for operational knowledge an agent cannot readily discover in the repository.

## 4. Prove the result

Run the repository commands independently of the skill for each new, modified or affected capability. Use authorized sources and disposable targets. Fix failures and rerun affected checks.

1. For shared IaC changes, compare persistent plans with the baseline. Require no new persistent changes. Never apply to prove parity.
2. Check restricted access without writing to the source. Exercise scoped execution on success, failure and cancellation. Check exit status and cleanup.
3. Create two independent environments. Have two consumers request the same new resource concurrently in one. Confirm one allocation and a shared marker absent from the other environment and source. Extend without losing state. Verify rejection of a mismatched disposable target.
4. Exercise a failed addition. Interrupt a run and recover from a fresh session. Destroy one environment twice. Verify its resources and dedicated state are gone, the other environment still works and unrelated state is intact. Report any backend-retained versions. Clean up every attempt, including temporary data and logs.

Record only what passed and when. Report unproven paths, blockers and remaining allocations. Preserve valid proof. An unchanged rerun must leave files unchanged.
