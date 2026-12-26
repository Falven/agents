---
name: pr
description: Open or update a pull request that a reviewer can approve or deny at a glance. Use when opening a PR or merge request, or writing its description.
---

# PR

Open a PR for the current branch, or update the one it has, so the **reviewer** can approve or deny it as fast as possible.

The reviewer has little attention to spare and none of your context: they have not seen the conversation and may not know what any module is for. Start at the highest level, then go deeper. Write few words, in ASD-STE100 Simplified Technical English, with the terms from `GLOSSARY.md`. Define a term before you use it.

Put what decides the review first, so the reviewer can decide without scrolling. Supporting detail follows, most useful first.

## What the reviewer needs

- **Feature**: what is different now, and why it matters.
- **Evidence**: proof that it works, in the form a person absorbs fastest. Show a UI change with a video or screenshots of the real app. For anything else, generate whatever visual makes the point clearest, such as a diagram, chart or before/after rendered from HTML, and include it as an image. Add test results when they prove something the visual cannot.
- **Out of scope**: compare the whole diff with what was requested, then tell the reviewer about any change they would not expect. Describe each at the level of behaviour or responsibility: what it affects, in plain words, and why it is there. Say so when there is nothing. Out-of-scope changes do not stop you from opening the PR.
- **Risk**: what merging could break, and whether it can be undone. A change that cannot be undone goes at the top.

## Publish

Use the repo's own Git host and its tooling. Upload the media to the PR so it stays out of the branch.

Done when you have viewed the published PR as the reviewer sees it, and every visual displays. Report the link, and anything you could not upload.
