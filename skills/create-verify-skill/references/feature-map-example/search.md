# Search notes

Opening the dialog alone needs no seed. For queries, require two active notes, Quarterly plan with body Draft budget and Grocery list with body Milk. Missing fixtures fail those paths. Archived notes are excluded unless Include archived is enabled.

## Browser

- `search-open` — Click the toolbar button with `control-notes browser click --role button --name "Search"` or press `/` outside a text field with `control-notes browser press --key "/"`. Check the Search notes dialog and focused empty searchbox separately for each selected entry.
- `search-match` — In the dialog run `control-notes browser fill --role searchbox --name "Search notes" --value "quarterly"`. Wait for the current query after debounce. Expect only Quarterly plan. Repeat with `--value "budget"`. Expect the same note with a matching excerpt.
  - When supported, capture settled budget results on each build. Match data, query and viewport. Diff `control-notes browser snapshot --aria --path "$PROOF/results.aria.txt"` outputs from separate runs. For visual changes compare `control-notes browser screenshot --path "$PROOF/results.png"` captures.
- `search-open-result` — From those results run `control-notes browser click --role link --name "Quarterly plan"`. Expect the dialog to close and the editor heading to read Quarterly plan.
- `search-empty` — From a fresh dialog run `control-notes browser fill --role searchbox --name "Search notes" --value "volcano"`. Wait for No matching notes.
- `search-clear` — With a query set, run `control-notes browser click --role button --name "Clear search"`. Expect an empty searchbox and Recent notes.

## CLI

`search-cli` — Run `control-notes cli -- notes search "quarterly" --format json`, then repeat with `"budget"` and `"volcano"`. Require exit 0 each time, only Quarterly plan for both matches and `[]` for the miss.
