import json
import re
import subprocess
import sys


def run_command(command, *args, password=None):
    try:
        result = subprocess.run(
            ["apw", "pw", command, *args],
            check=False,
            stdin=subprocess.DEVNULL if password is None else None,
            input=password,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
    except OSError:
        sys.exit("Cannot start the Apple Passwords integration. Check local setup.")

    if result.returncode == 9:
        sys.exit("No active session. The user must reconnect Apple Passwords locally.")
    if result.returncode:
        sys.exit(f"Apple Passwords operation failed (exit {result.returncode}).")

    try:
        data = json.loads(result.stdout)
        if data["status"] != 0:
            raise ValueError
    except (ValueError, KeyError, TypeError):
        sys.exit("Unexpected response from Apple Passwords.")
    return data


if len(sys.argv) not in (2, 4) or not re.fullmatch(
    r"[a-zA-Z0-9][a-zA-Z0-9.-]*", sys.argv[1]
):
    sys.exit("Usage: accounts.py HOST [--create USERNAME | --update USERNAME]")

host = sys.argv[1].lower()
if len(sys.argv) == 4:
    action, target = sys.argv[2:]
    if (
        action not in ("--create", "--update")
        or not target.strip()
        or target.startswith("-")
    ):
        sys.exit("Expected --create or --update followed by a username.")

data = run_command("list", host)
try:
    if not isinstance(data["results"], list):
        raise TypeError
    accounts = []
    for entry in data["results"]:
        domain, username = entry["domain"], entry["username"]
        if not isinstance(domain, str) or not isinstance(username, str):
            raise TypeError
        accounts.append({"domain": domain, "username": username})
except (KeyError, TypeError):
    sys.exit("Unexpected response from Apple Passwords.")

if len(sys.argv) == 2:
    print(json.dumps(accounts))
    sys.exit(0)

matches = [a for a in accounts if a["username"] == target]
if action == "--create" and matches:
    sys.exit("Username already listed for this site. No changes made.")
if action == "--update" and (len(matches) != 1 or matches[0]["domain"].lower() != host):
    sys.exit("Update requires one matching username on the exact hostname.")

if sys.stdin.isatty():
    sys.exit("Supply the new password through private stdin.")
try:
    password = sys.stdin.buffer.read().decode("utf-8")
except UnicodeDecodeError:
    sys.exit("Expected a UTF-8 password.")

# Reject passwords that would be silently trimmed during saving.
if not password or re.search(r"^[\s\ufeff]|[\s\ufeff]$", password):
    sys.exit("Expected a nonempty password without surrounding whitespace.")

run_command("save", "--stdin", host, target, password=password.encode("utf-8"))
print("Saved in Apple Passwords.")
