---
name: complain
description: "Complain about what slowed you down, filing at most two issues. Use when you finish a task, before your final reply, or when running the nightly complaints pass."
---

# Complain

For the **nightly** pass, follow [NIGHTLY.md](NIGHTLY.md) instead of the steps below.

A **complaint** is friction in the environment that cost you time on this task and will cost the next agent too: a flaky test, a broken script, a stale doc. Your own mistakes and the task's inherent difficulty don't count.

Only the agent that owns the whole task complains; a subagent reports friction to its parent.

## Steps

1. **Pick the worst.** Look back over the task for failed commands, retries, workarounds and wrong turns caused by bad docs. Keep the two that cost the most. Two is a cap: a smooth task gets none, so say so and stop.

2. **Check for a duplicate.** Search the open issues labelled `complaint`. If one has the same cause, comment on it with your evidence and cost. That uses up one of your two.

3. **File the rest.** Use the tracker in `docs/agents/issue-tracker.md`, or GitHub Issues on the current repo if that file is missing. File only in a repo the user owns; otherwise put the complaint in your reply. Label it `complaint`, creating the label if needed. Title it with the symptom, and write:

   ```markdown
   ## What happened
   <What you ran or read, what you expected, what you got. Quote the exact error.>

   ## Reproduce
   <Commit, then the exact commands. For intermittent failures, the observed rate, such as 2 of 5 runs.>

   ## Cost
   <What it cost you: retries, detours, minutes if you measured them.>
   ```

   Redact secrets, personal data and private hostnames from quoted output. Label any guess at the cause as a guess.

4. **Leave it broken.** The issue is the whole deliverable; the fix belongs to the nightly pass. A workaround the task needed can stay, and the complaint should mention it.

5. **Report.** End your final reply with one line and a link per complaint. If filing failed, include the full complaint there instead.
