---
name: create-provision-skill
description: "Generate or reconcile a project-local provision skill that reuses safe resources and isolates mutable state for development and testing."
disable-model-invocation: true
---

# Create a provision skill

Generate one `provision` skill per system, usually at the repository root in `.claude/skills/provision/` for Claude Code or `.agents/skills/provision/` for other Agent Skills harnesses. Apps that share infrastructure share the skill. Split only for independent systems.

## 1. Discover the whole system

On every invocation, read any existing skill and trace actual resource use from infrastructure definitions, configuration, application code, tests and setup commands. Follow references to accessible infrastructure repositories. Include local state, exclusive devices and external effects. Ask only about decisions the evidence cannot settle.

For each resource, identify its consumers, dependencies, location, supported operations, isolation boundary, data sources, access controls, capacity costs and everything provisioning leaves behind. Record secret locations only. Account for every resource, including those with no safe provisioning path.

## 2. Reconcile and implement

Invoke `writing-for-agents` and read its `SKILL-MECHANICS.md` before writing. Reconcile the entire resource map without asking the user to select resources. Add missing capabilities, repair invalid ones and preserve working implementations. Remove obsolete definitions and unused helpers. Check for outstanding allocations first. Keep recovery and cleanup support until owners remove outstanding allocations.

Prefer existing project commands and native platform controls. Fill gaps with executable helpers inside the skill. Keep changes within the skill directory. Propose any necessary outside changes separately. Obtain authorization for persistent infrastructure changes, changes to security boundaries or additional expense.

## 3. Choose resources and data

Teach the generated skill to infer the smallest sufficient set from the requested task, acceptance criteria and commands to run. Include dependencies on demand. Some tasks need nothing.

- **Isolation.** Isolate writes, exclusive access and unknown effects between independent environments. Share immutable resources and enforced read-only access when concurrent changes cannot invalidate results. Otherwise use a stable copy. Choose the fastest, cheapest logical or physical isolation that supports the operation and reliable cleanup. Disable unnecessary external effects. Use authorized sandboxes where possible. If isolation fails, report the gap and continue independent work. Never fall back to shared mutable services.
- **Placement.** Default to remote. Use local resources for lightweight work when faster and cheaper. Check capacity before expensive operations. Ask if placement remains unclear.
- **Data.** Choose empty, seeded, sampled or full relevant data. Establish approved read-only sources during generation. Exclude production by default. Allowlist required data, omit credentials and unrelated personal state, and verify relationships and task prerequisites. Prefer native branches or clones, then direct streaming. Remove temporary exports immediately, including on failure. Keep persistent copies only with explicit approval and a maintenance policy.
- **Starting state.** Distinguish fresh installation, current revision, upgrade and reproduction. Rehearse upgrades from the previous schema, data and migration history. Record source revision and acquisition time when available. Reuse compatible state. Never modify the source or overwrite another consumer's work.

## 4. Write the operating instructions

Give `SKILL.md` the YAML field `name: provision` and a model-facing `description` covering provisioning, safe reuse, inspection, recovery and cleanup of development and test resources. Enable automatic invocation. Keep the skill independent of other skills and orchestration workflows. Use the project's configuration and secret mechanisms to connect consumers.

An individual agent or orchestrator can own an environment. Reuse a compatible supplied environment, including its mutable state. Otherwise create an isolated one. Consumers can add resources to the supplied environment. Only the owner tears down the environment, including those additions. Sequence conflicting operations or isolate only the conflicting resource.

Give exact commands and observable results for these operations. Use native command names. Enforce safety in tooling wherever possible.

| Operation | Required behavior |
|---|---|
| Create | Assign a unique ID on first use. Track ownership from the first allocation. Return the ID and connection instructions. Concurrent requests for the same compatible resource converge on one ready instance. Preserve existing data when extending. On failure, undo only partial additions from that operation. |
| Status | Discover allocations, owners and locations in a fresh session, even after worktree removal. Prefer native metadata. Persist minimal nonsecret state only when needed. |
| Doctor | Check the effective target, access, isolation, version, data and readiness read-only. Before destructive actions, verify identity, ownership and authority against the actual target. Refuse ambiguity. |
| Destroy | After consumers finish, remove all owned resources, including temporary files, volumes, processes and credentials. Preserve borrowed resources and independent evidence. Verify removal through the platform. Continue after individual failures, report leftovers and keep retries safe. |

On success, failure or cancellation, consumers remove their own scratch state and the owner runs destroy. After interruption, resume by ID and finish cleanup. Never infer abandonment or schedule automatic deletion. Retain resources beyond completion only on explicit request.

Keep simple projects in one file. For larger systems, write a [minimal resource map](references/resource-map-example/README.md) in `resources/README.md`. Route readers only to the needed resource pages and their dependencies. Document each helper where used. Include no placeholders.

## 5. Prove the result

Run the generated commands for every new, modified or affected capability. Use disposable targets and authorized sources. Fix failures and repeat affected checks.

1. Create two independent environments. In one, have two consumers request the same new resource concurrently. Confirm one allocation. Write a marker through one consumer and read it through the other.
2. Verify the marker never reached the other environment or the source. Extend the first environment without losing state. Confirm the tooling refuses a mismatched target before any write.
3. Interrupt a run. Rediscover it from a fresh session and resume by ID. Exercise a failed addition and verify that earlier resources survive.
4. Destroy one environment twice. Verify its resources are gone and the other still works. Clean up every attempt, including temporary data and logs. Check for leftovers even on failure.

Record only what passed and when. Report unproven paths, blockers and remaining allocations. Preserve valid prior proof. An unchanged rerun must leave the generated files unchanged.
