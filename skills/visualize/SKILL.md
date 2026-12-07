---
name: visualize
description: "Show an interactive visual inline in the conversation with the html_preview and html_render tools. Use proactively to show how something works, to answer 'what happens when' or 'what changes if', to compare or inspect data, and for charts, maps, simulations, and UI mockups."
---

# Visualize

An **inline visual** is one small HTML page that the host shows in the thread, above your reply. Build one when seeing or operating the thing teaches more than prose does.

## Pick the form

Take the first row that fits.

| The user needs | Give |
| --- | --- |
| A file, site, page, or component in a project | Normal project work. This skill does not apply. |
| A table | A Markdown table in the reply |
| A static structure that labeled nodes and edges fully explain | A fenced Mermaid block in the reply |
| Motion, adjustable inputs, spatial layout, plotted data, or a UI to look at | An inline visual |

A request that only mentions data is answered in prose. An inline visual has to earn its place.

## Steps

Work silently. Your first message to the user is the final reply.

1. **Compose.** Choose the smallest composition that answers the question: one dominant visual, plus only the controls the user asked for or the explanation needs. Read the matching reference before you write:
   - Plotted data: [charts.md](charts.md)
   - Geography: [maps.md](maps.md)
   - A product UI, screen, or component: [mockups.md](mockups.md)
2. **Write** the page to `<short-lowercase-hyphenated-name>.html` in the session scratch directory. Follow [The frame](#the-frame). Use a file so that each fix is a small edit.
3. **Preview** with `html_preview`, passing the file `path`. Look at the screenshot and read `consoleMessages`. Done when all of these hold:
   - The console has no errors and no failed loads.
   - Text fits its container, and labels are clear of each other and of the frame edge.
   - Every color comes from a theme token and reads clearly on the thread background.
   - The primary interaction changes the visual. Confirm this by reading the handler against the element IDs it queries.
4. **Preview narrow** when the layout has columns or a chart: run `html_preview` again with `width: 390`. Done when the columns stack and the text still fits.
5. **Fix and repeat** steps 3 and 4 until both pass.
6. **Render** with `html_render`: the same `path`, a short `title`, and `height` set to the `contentHeight` from the last 728px preview.
7. **Reply** with at most two sentences on what the visual shows or what to try. The visual carries the data, so the reply adds only the conclusion. Speak about the subject, in the user's terms.

If the tool names are absent, search your tools for `html_render` once. If the host has no such tool, write a complete standalone HTML file, give its absolute path, and say that this host cannot show it inline.

## The frame

The host puts the page in a frame as wide as the reply: 728px on desktop, about 360px on phones. The frame takes its height from the content.

- **Page shape.** A complete document whose first line is `<!doctype html>`; the tools reject a file that starts any other way. Self-contained: inline `<style>` and `<script>`, one root element with a unique `id`, queried with `document.getElementById`. Markup is written literally, with real newlines and plain quotes.
- **Surface.** `html`, `body`, and the root stay transparent and unframed: no outer card, border, banner title, or side padding. Content is fluid from 728px down to 320px. Columns stack when they stop fitting.
- **Height.** Content sets the height. Charts, maps, and canvases get a fixed pixel height. Use `px`, `rem`, and `%` of width for sizing; the frame rejects `vh` and `height: 100%` on `html` or `body`.
- **Color.** Every fill, stroke, and text color is a theme token, so the page follows light and dark themes:
  - Surfaces and their text: `--background`, `--card`, `--popover`, `--muted`, `--secondary`, `--primary`, `--accent`, each with a matching `-foreground`
  - Lines: `--border`, `--ring`
  - Status: `--destructive`, `--warning`, `--success`, `--info`
  - Data series: `--chart-1` to `--chart-6`
  - Shape and type: `--radius`, `--font-sans`, `--font-mono`
  - Inside SVG, use `currentColor` or `var(--token)`. For canvas, read tokens with `getComputedStyle(document.documentElement).getPropertyValue(name)`.
- **Type.** The base sheet sets font and size (14px). Use two sizes: the base for content, 12px for secondary labels. Use weights 400 and 500. Changing numbers get `font-variant-numeric: tabular-nums`.
- **Boxes.** A box earns a background only when it holds a number summary, the current selection, or an input area. Give it `background: var(--card)`, `padding: 16px`, and `border-radius: var(--radius)`. Group everything else with spacing and alignment. Boxes stay one level deep.
- **Controls.** Native `button`, `input`, `select`, with a visible label and the current value and unit beside each slider. Style them from tokens. One filled `--primary` button per group at most.
- **Libraries.** Load scripts with a version-pinned URL from `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, `unpkg.com`, or `esm.sh`. Inline the data in the page; keep the page under 500 KB by aggregating or downsampling.
- **Motion.** Animate changes between states so marks travel to their new values. The first paint is static. Motion stops when the state settles, and `prefers-reduced-motion` turns it off.

## Composition

- **First paint answers the question.** The default state is already the useful one; interaction refines it.
- **One mechanism per state.** A value is changed by one control and shown in one place.
- **Controls are requested or essential.** Search, filter, reset, and export appear when the user asks for them.
- **Numbers live on the visual.** Put live values on the marks, the axes, or the control labels. Add up to three summary boxes only when changing metrics are the point.
- **Words stay in the reply.** The page holds labels, legends, units, and values. Explanations, formulas, and instructions go in the reply.
- **Explainers and simulations**: compact controls, one dominant visual, and one line of detail for the selected state. A step-through updates one visual in place.
- **Comparisons across several measures**: small multiples on a shared scale, all visible at once.

## Access

- Semantic HTML in native tab order, with the browser focus ring kept.
- Each chart, SVG, and canvas has an accessible name: `role="img"` with `aria-label`, or SVG `<title>` and `<desc>`.
- Dynamic results sit in an `aria-live="polite"` region.
- Meaning is carried by color plus a label, shape, or line style.
- Everything reachable by hover is also reachable by focus and tap. Tap targets are about 44px on touch.
