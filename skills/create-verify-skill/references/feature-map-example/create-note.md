# Create a note

Start each entry with fresh disposable data without the titles below. Restore it between runs. Keep proof outside that workspace.

## Browser

- `create-open` — Click the toolbar button with `control-notes browser click --role button --name "New note"` or press `n` outside a text field with `control-notes browser press --key "n"`. Verify a blank editor with Title focused for each selected entry.
- `create-save` — After opening, run `control-notes browser fill --role textbox --name "Title" --value "Release checklist"` and `control-notes browser fill --role textbox --name "Body" --value "Tag and publish"`. Expect Save note enabled. Run `control-notes browser click --role button --name "Save note"`. Expect Note saved and the new heading.
  - Reload with `control-notes browser reload`, then run `control-notes browser click --role link --name "All notes"` and `control-notes browser click --role link --name "Release checklist"`. Check both stored values. Save trims titles.
- `create-cancel` — From a fresh editor run `control-notes browser fill --role textbox --name "Title" --value "Discard me"`, then `control-notes browser click --role button --name "Cancel"`. Reload the returned list with `control-notes browser reload`. Expect no Discard me link.

## CLI

`create-cli` — Run `control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json`. Require exit 0, ID and title. Run `control-notes cli -- notes search "Created from terminal" --format json` in a fresh process. Expect the same ID and title.
