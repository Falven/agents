# Maps

Reference for geography in an inline visual. The frame rules in [SKILL.md](SKILL.md#the-frame) still apply.

- The map fills the composition. Add one compact detail line for the selected place, and only the controls the user asked for.
- Geometry comes from published data and is projected with `d3-geo`. Draw a schematic map only when the user asks for one.
- Give the SVG a fixed pixel height and fit the projection to the features with `projection.fitSize([width, height], collection)`.

## Sources

| Area | Load | Convert |
| --- | --- | --- |
| World countries | `https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json` | `topojson.feature(world, world.objects.countries)`; `feature.id` is the ISO 3166-1 numeric code, `feature.properties.name` the English name |
| US states | `https://cdn.jsdelivr.net/npm/us-atlas@3/states-10m.json` | `topojson.feature(us, us.objects.states)`; `feature.id` is the two-digit FIPS code |
| US counties | `https://cdn.jsdelivr.net/npm/us-atlas@3/counties-10m.json` | `topojson.feature(us, us.objects.counties)`; `feature.id` is the five-digit FIPS code |

- Load `https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/dist/topojson-client.min.js` for the conversion.
- Fetch the JSON with `d3.json(url)`.
- Use `d3.geoAlbersUsa()` for the United States and `d3.geoNaturalEarth1()` for the world.
- For cities, neighborhoods, or postal areas, use official open-data GeoJSON for that place, and confirm in the preview that it loaded.

## Joining data

- Join your values to features by the code in the table. Log the count of unmatched rows to the console and fix the join until it is zero.
- Choropleth: a sequential ramp from `--muted` to `--chart-1` using `color-mix(in oklab, var(--chart-1) <pct>%, var(--muted))`, with a small legend showing the low and high values and the unit.
- Points: project `[longitude, latitude]`, and show the surrounding region behind them so the locations read as places.

## Check

In the preview screenshot, confirm that the basemap is drawn, that every point sits on land where expected, and that labels are readable. A blank map means a failed load or a wrong object name; read `consoleMessages`.
