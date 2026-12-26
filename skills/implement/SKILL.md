---
name: implement
description: Implement a spec and its tickets, a plan, or what was just discussed, in code.
disable-model-invocation: true
---

# Implement

You have been provided a spec, a plan, or just this conversation.

A spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/init-artifacts`.

The goal is the entire plan or spec implemented with `/ponytail` on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

**Implementer subagents** should be run in the background, where possible, for maximum concurrency. Start every subagent with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

## Steps

1. Read the spec and tickets, when the work has them, to understand the task graph.

2. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 6 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

3. **Write down what was agreed**, before any code. Subagents cannot see this conversation. **Agreed** means the user said it or accepted it; list your own unanswered suggestions to the user as open, and keep them out of the files.
   - **Terms and decisions:** call the Skill tool with `domain-modeling` to record what the conversation settled.
   - **Spec and tickets**, when the work needs more than one ticket:
     - Missing: call the Skill tool with `to-spec`, then `to-tickets`.
     - Already written or updated for this work: use them as they are.
     - Older than what was agreed: edit them in place.

   Work that fits one ticket needs neither: put what was agreed in the implementer's prompt.

   Commit every file this changes on the integration branch, so each worktree starts with it. Done when everything the user agreed to is somewhere a subagent will read it.

4. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

5. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

6. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

7. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

8. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**.

9. Call the Skill tool with `land` on the integration branch. It delivers through the draft PR when one exists, and as a local fast-forward otherwise; after a fast-forward, resolve each ticket the way the issue tracker closes work.

10. Clean up all **implementer subagent** worktrees.
