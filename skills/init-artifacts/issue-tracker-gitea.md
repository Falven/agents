# Issue tracker: Gitea

Issues and specs for this repo live as Gitea issues. Use the `tea` CLI for all operations.

## Conventions

- **Create an issue**: `tea issues create --title "..." --description "..."`. Use a heredoc for multi-line bodies.
- **Read an issue**: `tea issues <number> --comments --output json`.
- **List issues**: `tea issues list --state open --fields index,title,body,labels,comments --output json` with appropriate `--labels` and `--state` filters. `comments` is a count here; get the text as in **Read an issue**. Results are paged: raise `--limit` or step `--page`.
- **Make an issue a sub-issue of a parent**: Gitea has no sub-issues, so put `Part of #<parent>` at the top of the child body.
- **Blocking**: Gitea's **native issue dependencies**, the canonical, UI-visible representation. Add an edge with `tea api -X POST 'repos/{owner}/{repo}/issues/<child>/dependencies' -f owner=<owner> -f repo=<repo> -F index=<blocker>`, where `<blocker>` is the blocker's `#number`. Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. A ticket is unblocked when every blocker is closed; Gitea refuses to close it before then.
- **Count open blockers**: `tea api 'repos/{owner}/{repo}/issues/<n>/dependencies?limit=50' | jq '[.[] | select(.state == "open")] | length'` (0 means startable).
- **Comment on an issue**: `tea comment <number> "..."`
- **Apply / remove labels**: `tea issues edit <number> --add-labels "..."` / `--remove-labels "..."`. `tea` silently drops a label the repo doesn't have, so check `tea labels list` and create a missing one with `tea labels create --name "..." --color "#rrggbb"`.
- **Close**: post the explanation with `tea comment <number> "..."`, then `tea issues close <number>`.

Infer the repo from `git remote -v`; `tea` does this automatically when run inside a clone, and fills in `{owner}` and `{repo}` in `tea api` paths. `tea api` exits 0 even when the request fails, so read the response.

File issues only into the user's own repo. Never file into `mattpocock/skills` (the repo these skills come from) unless the user owns it. A clone can have several remotes, so before the first `tea issues create` of a session, check the target with `tea api 'repos/{owner}/{repo}' | jq -r .full_name` and confirm it with the user if it is not their repo.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests; `/triage` reads this flag.)_

When set to `yes`, PRs run through the same labels and states as issues, using the `tea pulls` equivalents:

- **Read a PR**: `tea pulls <number> --comments`, and `tea api 'repos/{owner}/{repo}/pulls/<number>.diff'` for the diff.
- **List external PRs for triage**: `tea api 'repos/{owner}/{repo}/pulls?state=open&limit=50' | jq '.[] | {number, title, author: .user.login, labels: [.labels[].name]}'`, then keep only PRs whose author has `read` or `none` from `tea api 'repos/{owner}/{repo}/collaborators/<author>/permission' | jq -r .permission`.
- **Comment / label / close**: `tea comment`, `tea pulls edit --add-labels`/`--remove-labels`, `tea pulls close`.

Gitea shares one number space across issues and PRs, so a bare `#42` may be either: resolve with `tea pulls 42` and fall back to `tea issues 42`.

## When a skill says "publish to the issue tracker"

Create a Gitea issue.

## When a skill says "fetch the relevant ticket"

Read it as in **Read an issue** above.
