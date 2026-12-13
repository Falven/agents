---
name: passwords
description: List usernames, check for an account, or create or update a saved login in Apple Passwords on macOS.
---

# Apple Passwords

Use only the bundled script from this directory. Never retrieve passwords or verification codes. Leave setup and sign-in to the user. On failure, report the error and stop.

## Lookup

```sh
python3 scripts/accounts.py example.com
```

Report only matching domains and usernames, or yes/no for an existence check. An empty array means no match.

## Create or update

Use the requested hostname and username. Saving changes Apple Passwords only. It does not change the password on the website.

For a user-supplied password, use `request_secret` with `delivery: "file"`. Redirect the returned file directly to stdin. Never inspect its contents or put a password in chat or command arguments.

```sh
python3 scripts/accounts.py example.com --create 'alice' < "$file"
python3 scripts/accounts.py example.com --update 'alice' < "$file"
```

Run only the requested operation. If asked to generate a password, pipe `python3 -c 'import secrets; print(secrets.token_urlsafe(24), end="")'` directly into that command instead of using the file. Confirm the save from the script's success message.
