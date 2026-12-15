# Changelog

## 0.1.9 — 2026-12-15

- Changed the finite halo to one-second pulses: ten on the homepage and three on other frontend pages, then fully invisible.
- Preserved reduced-motion exclusion, unchanged interaction/layout and no replay on unit toggles. Admin previews excluded. No JavaScript, settings, content or schema changes.

## 0.1.8 — 2026-12-14

- Added a homepage-only four-second golden halo on unit controls, fading completely and never looping.
- Uses a non-intercepting pseudo-element, preserving button dimensions, interaction, focus styling and normal shadow.
- Respects prefers-reduced-motion and does not replay on toggle/DOM refresh. No JavaScript, settings, storage or schema changes.

## 0.1.7 — 2026-12-14

- Added complete density-unit parsing before ordinary mass conversion: lbs/cu.ft, cubic foot/feet and ft³/ft^3/ft3 notation convert to kg/m³.
- Uses exact pound/foot definitions and the existing rounding preference; 34 lbs/cu.ft becomes 544.6 kg/m³ at one decimal.
- Reuses original-text restoration and immutable form values. No authored-content, stored catalog, settings or database schema changes.
- Regression coverage includes all four published Features-page density labels, unsupported compound units, dynamic insertion and repeat toggles.

## 0.1.6 — 2026-12-07

- The existing unit toggle now converts lb/lbs/pound/pounds to kilograms alongside inches to centimetres, including explicit labels without spaces such as `67lb`.
- Supports fractional/decimal weights, ranges and comma-grouped thousands with exact factor 0.45359237 and the existing precision setting. Currency-like pound text, model/URL tokens, mixed pounds/ounces and force/torque/density units are conservatively excluded.
- Exact original restoration and immutable submitted values reuse the existing DOM engine. Stored product weights, author content, quote values and custom button labels are not rewritten.
- Updated screen-reader announcements, settings help and isolated live weight preview. Existing in/cm preference/option values remain compatible; no new settings keys or migrations.

## 0.1.5 — 2026-12-07

- Fixed protective-blanket descriptions: distinguish a square table's linear side length from actual square-inch/area notation.
- Recognize bounded catalog descriptions with brand, size and shape words before table/blanket/cover nouns, and standalone round/oval/rectangular/square dimension labels. This fixes all 13 measured descriptions on the reported page rather than one hardcoded phrase.
- Convert both dimensions around tightly joined x/× operators and add readable metric spacing. Exact original inch text is still retained for reversal.
- Refreshed development-only undici to 8.14.1 within jsdom's existing supported range to clear the current high-severity audit findings; no Node dependencies are shipped to WordPress.
- Added whole-list, dynamic option, form-value, model/prose and genuine area/volume regression coverage. Existing diameter and parenthetical-title fixes remain covered. No settings or database migration.

## 0.1.4 — 2026-10-15

- Recognize Dia/Dia./Diam/Diam. diameter abbreviations after inch symbols, including the related-product title `Round 60″ Dia`.
- Preserve spelling, punctuation, links and stored titles while converting only the measurement; case-insensitive suffix matching retains whole-word boundaries.
- Added related-card/dynamic-card restoration tests and checks excluding unrelated words such as diagram/dialogue. The parenthetical-dimension fix remains covered. No settings or database changes.

## 0.1.3 — 2026-10-15

- Fixed inch-symbol measurements before parenthesized or bracketed annotations, including `Rectangle 30″ x 72″ (seats 6)`; both dimensions now convert while the seating count stays unchanged.
- Kept ambiguous bare-English `in`, quoted prose, feet compounds and area/volume notation protected.
- Added exact-title, punctuation/quote-variant, dynamic option-value and reversible DOM regression tests. No settings, product content or database schema changes.

## 0.1.2 — 2026-10-08

- Added separate inch/centimetre button text fields with original wording as defaults.
- Applied custom labels to every frontend control, shortcode, dynamic fallback and live preview, including accessible names.
- Added plain-text sanitization, empty-label fallback, Unicode-safe 60-character bounds, and responsive wrapping.
- Extended the existing settings option with label_in/label_cm; no authored content or product data migration.

## 0.1.1 — 2026-10-06

- Added native WordPress color pickers for background and text, keeping strict six-digit hex validation.
- Replaced static buttons with a live scoped preview that reuses the real frontend button CSS.
- Preview reflects radius, edge offset, corner, placement toggles, units, and rounding without saving or touching browser preference.
- Added responsive settings layout, invalid-color help, admin-only asset gates and preview tests. Existing option schema/settings are unchanged.

## 0.1.0 — 2026-10-06

- Initial display-only inch-to-centimeter toggle with exact original restoration.
- Independent floating, header-menu, and footer placements plus shortcode.
- Rounding, initial units, visitor preference, custom selectors and scoped appearance settings.
- Dynamic text/quote-label handling while preserving form values.
- Automated PHP and browser-DOM tests, staging verification, and installable package.
