---
name: plan
description: Question the user relentlessly about a plan, decision, or idea. Use only when the user asks to be questioned, grilled or stress-tested, or another skill calls for it.
---

# Plan

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

When the plan involves a project's domain model, call the Skill tool with "domain-modeling" before the first round. Capture terms and decisions as they are resolved.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Put the questions with real trade-offs first and those likely to get a plain "agreed" last, so the user can answer "agreed to the rest". Include visualizations with `/visualize`, but only when they are simple and help visually illustrate the point. Define made up terms up-front. Then wait for the user's answers before the next round. If the user is referencing a separate system, then before asking any questions, check what it does first and either accept that as the answer, or provide it as part of the context when our implementation differs or if the solution is unclear.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>
[⬅️ **<reference name>**: <what the reference does>]
➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>
[⬅️ **<reference name>**: <what the reference does>]
➡️ <your recommended answer>
```

Word each question so "yes" or "agreed" accepts your recommended answer. After formulating, format the full question, reference, and recommended answer as asd-ste100:

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

Call the Skill tool with "domain-modeling".
