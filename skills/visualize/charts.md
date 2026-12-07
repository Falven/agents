# Charts

Reference for plotted data in an inline visual. The frame rules in [SKILL.md](SKILL.md#the-frame) still apply.

## Tooling

- **Hand-written SVG** for a few directly labeled values: bars, a sparkline, a simple timeline.
- **D3** for scales, axes, and statistical or dense plots. Load `https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js`.

## Layout

- Start with the plot. A named dataset or a one-off analysis is a chart with a short title, and nothing else.
- Draw on the transparent thread surface. A thin `--border` frame around the plot area is the only chrome.
- Size each SVG from its container: measure the container width, set `viewBox` to that width and a fixed pixel height, and redraw from a `ResizeObserver`. Text then stays at true size at every width.
- Reserve the left margin from the longest formatted y tick, 56px at minimum.
- At 390px wide, show four x ticks at most and stack side-by-side panels.

## Scales and marks

- Compute domains from the data, including error ranges and reference lines, and pad them. Bar charts start at zero.
- Keep every mark inside the plot area. Inset the range by the marker radius.
- Grid lines are 1px `--border`. Axis and label text is `--foreground` or `--muted-foreground` at 12px.
- Bars, segments, and meter fills are flat fills. Tracks are a subtle `--muted` fill.

## Color

- One measure uses `--chart-1`. Add `--chart-2` to `--chart-6` only when a series or category must stay identifiable across the chart.
- Peers of the same kind share one color. Highlight the one that matters with full opacity and mute the rest.
- Series color goes on lines, marks, and legend swatches. Values and labels stay neutral.
- A mapping from category to color holds across every panel.

## Labels

- Each axis has a title naming the quantity and its unit.
- Label important values directly on the marks.
- Label series at the line end when there is room. Use one compact legend when direct labels collide.
- After drawing, compare label bounding boxes. Where two overlap, drop the less important one.

## Interaction

- Multi-series line charts: one vertical guide at the pointer, one marker per visible series, and one tooltip listing every series at that x. Find the nearest sample with `d3.bisector(d => d.x).center(values, x)`.
- Isolated marks: a transparent hit target at least 32px across. Dense scatter: one overlay that finds the nearest point.
- The tooltip is one shared element in `--popover` and `--popover-foreground`, with `pointer-events: none`, positioned inside the root. Tap pins it on touch.
- Legend entries are real `<button aria-pressed>` elements that look like inline text with a swatch. Each toggles its series, markers, and tooltip row together.
- Changing a control moves the existing marks to their new values with a short transition.

## Forms

| Data | Form |
| --- | --- |
| Change over time | Line; area for a single cumulative measure |
| Ranking | Horizontal bars, sorted, labeled at the bar end |
| Share of a whole across periods | One stacked bar per period |
| Distribution | Histogram, or box plots on a shared scale |
| Two measures per item | Scatter with direct labels on the outliers |
| Parallel work or phases | Lanes on one shared time axis |
| Many categories by two dimensions | Heatmap grid, one short label per cell, one small legend |
