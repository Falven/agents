---
name: land
description: "Land a finished branch on the default branch: rebase, prove it works, deliver as a local fast-forward or a PR, clean up. Use when work on a branch or worktree is done and has to reach the default branch."
---

# Land

**Land** the current branch: its commits reach the default branch, proven to work, with nothing temporary left behind.

Deliver as a local **fast-forward**. Deliver as a PR instead when the user asks for one, the branch already has one, or the issue tracker closes work through PRs.

## Steps

1. **Prepare.** Commit the branch's work, then rebase it onto the tip of the default branch, resolving conflicts so both behaviours survive. Done when the branch sits directly on that tip with a clean working tree. Stop and report when the tree holds changes you did not make, or a conflict forces you to drop one side's behaviour.

2. **Prove.** Run the tests that cover the functionality the branch changed, on the rebased branch; never the full suite. Only a branch whose affected tests are green lands. Then prove each user-facing feature the branch added or changed with the app's **verification skill**, as described below. Done when those tests are green and every such feature has evidence and a feature map entry.

3. **Deliver.**
   - **Fast-forward:** from the checkout that holds the default branch, run `git merge --ff-only <branch>`. A refusal because the default branch moved sends you back to step 1; rerun the affected tests every time, and redo the drives when the rebase had conflicts. A refusal because that checkout has uncommitted changes in the way is the user's work in progress: stop and report.
   - **PR:** push the branch. Open a PR, or update the branch's existing draft and mark it ready. Include the evidence from step 2.

4. **Clean up.** When the branch lives in its own worktree, first copy its evidence to the same relative path in the checkout that holds the default branch, then remove the worktree. On the fast-forward path, delete the branch with `git branch -d`: it refuses an unmerged branch, and that refusal means the landing did not happen. On the PR path the branch stays until the PR merges. Remove every temporary file and folder you created outside the repo. Done when `git worktree list` no longer shows the worktree and the evidence exists at the path you will report.

5. **Report.** Give the landed commit range or the PR, the features driven with their evidence, and the feature map entries added or changed. When step 2 had no verification skill to use, say "tests only" and name the app that lacks one.

## The verification skill

A **verification skill** is a project-local skill that launches the real app, drives it the way a user does, and captures evidence. Find it by searching the checkout for `verify-*` directories under `.claude/skills/` or `.agents/skills/`, at the repo root and inside each app the branch changed, and read its `SKILL.md` directly: an app-scoped skill is often missing from your skill list. Use the one for each app the diff touches.

- **Drive.** Drive every user-facing feature the branch added or changed, following that skill's own launch, drive, evidence and cleanup sections. A feature that fails its drive stops the landing: report it with the evidence.
- **Map.** Then make the skill's **feature map** match what you drove: add an entry for each new feature, and correct the entry of each feature the branch changed or removed. Keep the map's existing shape, and write each entry from the drive that just worked, so an agent reading it cold can repeat that drive. Commit the map on the branch so it lands with the feature.

A branch with no user-facing change, or an app with no verification skill, is proven by its affected tests alone.
