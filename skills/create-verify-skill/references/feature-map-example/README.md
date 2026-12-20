# Notes verification map

- [Create a note](create-note.md) — toolbar and keyboard editor, save, cancel, CLI creation and persistence.
- [Search notes](search.md) — toolbar and keyboard dialog, title and body matches, open result, empty state, clear and CLI queries.

For a Search button change, check just its dialog and focus. For shared matching, run matches and misses through each browser entry and the CLI. A Search audit also covers opening results and clearing. Count only exercised paths.

Start each path in the run's disposable Notes workspace. Start browser paths at All notes with page focus. Only CLI paths require `notes` on `PATH`. Save each action and result in its own `PROOF=artifacts/$RUN_ID/<scenario>/<entry>/` directory. For CLI commands retain stdout, stderr and exit code.
