# UI mockups

Reference for showing a product UI in an inline visual. A mockup pictures someone else's product, so it carries that product's look instead of the thread's.

## Product styling

- Inside the mockup, define the product's own colors, type, surfaces, and controls as CSS custom properties scoped to the mockup root. This replaces the theme-token rule from [SKILL.md](SKILL.md#the-frame) for everything inside the product surface.
- Follow the host theme with `light-dark(<light>, <dark>)` values and `color-scheme: light dark` on the mockup root, unless the user asks for a fixed theme.
- Take the product's chrome, navigation, type, and content from what the conversation already shows. When that is missing, infer a design from the platform and the request.
- Product windows, cards, menus, and popovers get opaque backgrounds. The area around the product stays transparent.
- Content is realistic: real-looking names, dates, and amounts, and states the product would really show.
- Icons come from one library loaded by pinned URL, for example `https://cdn.jsdelivr.net/npm/lucide@0.469.0/dist/umd/lucide.min.js` with `<i data-lucide="search"></i>` and `lucide.createIcons()`.

## Framing

- **Contained**: a component, dialog, small feature, or phone screen sits as a compact product surface, centered in the frame. A phone screen is about 360px wide.
- **Full page**: a desktop window or app shell spans the full frame width, with app-wide navigation in the app chrome and local controls inside their component.

## Variants

When alternative designs would help the user choose, show up to three without being asked.

- Make the designs differ in layout and interaction, beyond color.
- Show one at a time, switched by a row of tabs above the product surface: `role="tablist"` with `role="tab"` buttons, each panel `role="tabpanel"`, inactive panels `hidden`. The tabs sit outside the product styling and use theme tokens.
- Name each design with one descriptive word, such as `Compact` or `Editorial`, so the user can refer to it.
- Give every panel the same height, sized for the tallest design, so the tabs stay in place.
- Keep each panel's DOM alive when switching, so its local state survives.
- Show designs side by side only when the user asks for a simultaneous comparison.

## Interaction

Make the main path of the mockup work locally: tabs switch, toggles flip, a form validates. Everything stays inside the page.
