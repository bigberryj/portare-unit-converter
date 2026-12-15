# Portare Unit Converter

Display-only inch-to-centimeter and pound-to-kilogram switching for WordPress, including Brizy-rendered content, WooCommerce labels, and asynchronously opened Portare quote forms. Version 0.1.7.

## Installation

1. Upload the `portare-unit-converter` folder to `wp-content/plugins`, or upload the packaged ZIP through **Plugins → Add New → Upload Plugin**.
2. Activate **Portare Unit Converter**.
3. Open **Settings → Portare Unit Converter**.
4. Choose floating, header-menu, footer, or any combination. The default is a bottom-right floating control with inches initially displayed.

PHP 7.4+ and WordPress 6.0+. No WooCommerce dependency, external service, conversion API, or runtime package installation.

## Controls and settings

- Enable or disable the complete frontend enhancement.
- Independently select floating, header, and footer placements; all switches share one visitor preference.
- Select any floating corner, offset, colors, and radius.
- Edit the button text separately for inches and centimeters. Labels describe the active units, apply to all placements and the shortcode, and update both preview samples immediately. Plain text only, maximum 60 characters; blank labels revert to `Units: in` / `Units: cm`. Longer labels wrap on smaller screens.
- Pick background/text colors with the WordPress color picker, or type a six-digit hex value. The live preview updates immediately as you change colors, radius, edge spacing, placements, initial units, and rounding.
- Preview inches and centimeters side by side, and click a preview button to try the example. Previewing never saves settings or changes a visitor's unit preference; click **Save Changes** to apply the configuration to the website. Invalid hex values keep the last valid preview color and show validation help.
- Choose header menu location; desktop/mobile menu integration includes a DOM fallback for page-builder headers.
- Optional header/footer CSS selectors for custom layouts. Invalid selectors fail safely.
- Choose initial inches or centimeters and whether the visitor's choice persists across pages in browser-local storage.
- Set rounding from zero to three decimals. Trailing zeroes are omitted.
- Place `[portare_unit_toggle]` in a shortcode-capable builder block for custom positioning. No automatic placement is required if a shortcode is used.

The button reports the active display units. Clicking `Units: in` changes supported inch and pound measurements to centimeters and kilograms; clicking `Units: cm` restores the exact original authored text, rather than converting rounded values back mathematically.

## Homepage introduction

On each page load, the unit button has a soft golden halo that pulses once per second for ten seconds on the homepage and three seconds on other frontend pages, then stops completely. It does not replay when changing units. Admin previews are excluded. Visitors requesting reduced motion get the unchanged static button. This is a CSS-only decorative layer: no extra requests, timers, settings, storage or content changes.

## What gets converted

Supported text includes integer/decimal inch measurements, fractions, Unicode fractions, ranges, and dimensional groups with explicit inch units. Examples include `72" L x 30" W`, `3/8″ wide`, and dynamically loaded quote option labels such as `30" h`. Pound measurements support lb/lbs/pound/pounds, decimals, fractions, ranges and comma-grouped thousands using 1 lb = 0.45359237 kg. One toggle changes both length and weight; the same decimal setting applies to both. Numbers without supported units remain untouched. Density labels such as `34 lbs/cu.ft`, `lb/ft³` and pounds per cubic foot convert to kg/m³ using 0.45359237 / 0.3048³; `34 lbs/cu.ft` displays as `544.6 kg/m³` at one decimal. Mixed pounds/ounces, force, torque, unsupported compound units and obvious British-currency contexts are conservatively excluded.

Conversion only touches DOM text nodes. It never rewrites the WordPress database, Brizy layouts, URLs, product variation keys, quote selection values, prices, customer input, or stored quote records. An option without an explicit value is pinned to its original value before its visible label changes, preserving form submission semantics.

Add `data-puc-ignore` to an element to exclude its contents. Scripts, styles, editable areas, inputs, textareas, code, SVG, admin toolbar, and converter controls are excluded automatically.

## Honest limits

- Text embedded in images, videos, downloadable PDFs, CSS generated content, cross-origin frames, or closed shadow roots is not DOM text and is not converted.
- Ambiguous unlabelled numbers are not guessed. Label measurements with inches or a double-prime symbol.
- A number and unit split across separate HTML text nodes are not joined; keep the measurement together in its text element.
- Feet-and-inches combinations and square/cubic inches are intentionally not supported as linear inch measurements.
- Browser storage can be unavailable in private/restricted contexts. Switching still works for that page, and persistence problems are reported.
- An arbitrary new third-party widget could derive business logic from visible text; check such integrations before rollout beyond staging. Portare's quote controls use separate immutable values.
- Automatically inserted footer controls require a `wp_footer()` hook; standard WordPress/Blocksy themes include it. Header DOM fallback is available for builder menus, with a visible fallback if the requested header cannot be found.

## Development and tests

```sh
npm ci
npm test
php qa/lint.php
php tests/run-tests.php
```

Only development tests need Node dependencies; the installed plugin is dependency-free. `scripts/package.py` creates an installable ZIP under `dist/`, omitting development dependencies, Git history, and QA/private session files.

Documentation: [architecture](docs/architecture.md), [settings schema](docs/schema.md), [deployment and rollback](docs/deployment.md), [security](docs/security.md), and [changelog](docs/changelog.md).
