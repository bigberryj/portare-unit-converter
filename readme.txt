=== Portare Unit Converter ===
Contributors: bigberryj
Tags: inches, centimetres, units, display
Requires at least: 6.0
Requires PHP: 7.4
Stable tag: 0.1.9
License: MIT

Display-only inches to centimetres and pounds to kilograms toggle. No WooCommerce dependency.

== Description ==
A lightweight sitewide frontend enhancement for explicitly labelled inch and pound measurements. Metric mode converts both to centimetres and kilograms using the same rounding setting; existing custom button labels are preserved. Authored posts, Brizy content, product dimensions, WooCommerce variation payloads, prices and numeric form inputs are never rewritten. Turning back to inches restores the original display text.

Choose floating, header/menu and footer placements independently, or use [portare_unit_toggle] anywhere shortcodes are rendered. All controls stay synchronised by the frontend script. Settings are under Settings > Portare Unit Converter and require manage_options. The Settings API protects saves with its nonce and capability checks.

Default: enabled, floating bottom-right, inches initially, remember visitor units, one decimal place, 20 px edge offset, 8 px radius, background #173942 and text #ffffff. Header/footer are off. With inches initially, no conversion happens until a visitor toggles unless a remembered centimetre preference applies. The remember option uses this browser's local storage; it does not create user accounts or send preferences to a server.

Registered header menu locations are validated on save. Blocksy menu_1 is the default; menu_mobile is a mobile fallback. The native footer menu is not decorated. Optional bounded plain CSS selectors allow builder header/footer mounting; leave blank for automatic fallback. Global disable prevents assets and all controls, including shortcodes. Brizy editing/iframe/preview requests and wp-admin are excluded.

== Installation ==
1. Copy the complete portare-unit-converter folder into wp-content/plugins/.
2. Activate Portare Unit Converter.
3. Open Settings > Portare Unit Converter, choose placements and Save Changes.
4. Purge any frontend/page cache after changing settings.

== Frequently Asked Questions ==
= What cannot be converted? =
Images, PDFs, unlabelled numbers and numeric inputs. Only display text is enhanced; stored content and commerce values remain untouched.

= Can I exclude content? =
Put data-puc-ignore on an element to exclude its subtree from conversion.

= Can I put a toggle in a builder? =
Use [portare_unit_toggle] in an element that renders WordPress shortcodes. It works independently of automatic placements while globally enabled. Builder previews intentionally do not convert content.

= Can I preview button colours before saving? =
Yes. WordPress colour pickers and a live preview update the button background, text colour, radius, edge offset and placement immediately. Preview buttons demonstrate both unit states. Changes stay inside the settings preview until Save Changes; the live website and browser unit preference are not modified by preview clicks.

== Changelog ==
= 0.1.9 =
Unit-button halo now pulses for ten seconds on the homepage and three seconds on other frontend pages, then stops completely. Reduced-motion visitors remain excluded.

= 0.1.8 =
Added a homepage-only four-second golden halo to draw attention to the unit button. Stops completely, respects reduced motion and does not replay when units are toggled.

= 0.1.7 =
Added density conversion from pounds per cubic foot to kg/m³ using the existing toggle and rounding setting. Original text and submitted values are preserved.

= 0.1.6 =
Added pounds-to-kilograms conversion to the existing toggle. Supports lb/lbs/pound/pounds, exact restoration and shared rounding; includes a weight sample in the live preview. Existing labels and stored product/quote data are preserved.

= 0.1.5 =
Fixed square/round protective-blanket table descriptions, brand/size-qualified table measurements and tightly joined compound dimensions. Genuine area/volume notation remains excluded; toggling back restores original text.

= 0.1.4 =
Fixed diameter abbreviations after inch symbols, including related-product titles like Round 60″ Dia. Supports Dia/Diam with optional period; keeps whole-word safeguards and exact restoration.

= 0.1.3 =
Fixed the last inch measurement being skipped before parenthetical annotations such as (seats 6). Added regression coverage while preserving ambiguity and unsupported-unit safeguards.

= 0.1.2 =
Custom text for each unit button state, immediate label preview, safe plain-text validation, and responsive label wrapping. Defaults retain the original wording.

= 0.1.1 =
Native colour pickers, scoped live button/placement preview and responsive settings layout. Existing settings are preserved.

= 0.1.0 =
Initial release: display-only conversion, shared accessible controls, strict settings, theme/builder placement options and configuration-only uninstall.
