GALACTIC EXPLORATION ARCHIVE v1.0.4.8 — ACULON EMPIRE
USER AND DEPLOYMENT GUIDE

INSTALLATION AND UPDATES
Android: open https://ooldersje.github.io/galactic-exploration-archive-0.6/ in Chrome, wait for the offline cache, then use Install app or Add to Home screen. Desktop: open the same URL in a compatible browser such as Chrome or Edge and use its installation menu. Installation availability varies by browser.
Maintainer: export a ZIP backup, save unfinished work, upload all six deployment files to the existing repository root in one commit, wait for Pages deployment, open the app online and apply the update. Confirm v1.0.4.8 and verify data. Never clear browser data to force an update. Keep the same URL. Do not upload personal backups to GitHub.

EXPLORER WORKFLOW
Dashboard: browse counts, galaxy/region/system hierarchy, favourites, recent discoveries and saved searches. Select a count to filter the catalogue.
Register: choose Planet (also moons), Flora, Fauna or Mineral. Enter original name and required location or parent world. Custom names are optional. Expand sections as needed. Save incomplete surveys with unknown fields blank. For moons choose a parent planet in the same system if known. Register the world before associated discoveries.
Planetary surveys: enter biome, exact planetary type, weather, sentinel activity, environment, resources, survey counts and points of interest. Select twelve portal glyphs or leave the address blank. Known weather descriptions classify automatically; ambiguous descriptions require a manual choice. Enter in-game totals separately from locally catalogued counts.
Flora: record growth form, age, roots, nutrient source, habitat, size, colours, resources and observations.
Fauna: record body form, rarity, behaviour, diet, activity, distribution, dimensions, locomotion, physical traits, feeding and companion properties.
Minerals: record formation, metal content, texture, transparency, abundance, mining equipment and resources.
All catalogues: add discoverer, date, notes, tags, favourites, Atlas upload status and photographs. Associated records support coordinates and local environment. Drafts preserve unfinished fields and pending photos; wait for the saved status. Save discovery to commit it. Edit existing records from their profiles. Duplicate warnings allow intentional separate records.
Search: combine location, text, environmental and catalogue filters; remove individual filter chips; save presets; switch grid/list; sort and navigate pages. PDF results cover all matches, not only the current page. Open a record for its profile, related discoveries and photograph gallery.
References: select a category, search, add, edit, archive or restore entries. Historical record descriptions remain textual; editing a reference does not rename old records automatically.
Exports: configure the standard detailed imperial PDF, scope, title, author, organisation, date, introduction, content and privacy. Review notes and photographs manually for private information. Disabling coordinates excludes the whole point-of-interest field. CSV exports catalogue data without photos. ZIP and JSON preserve archive data; ZIP stores photos separately and deduplicates identical files. Keep backups outside browser storage. Import supports replacement or merge with ID conflict policy; replacement removes current data. Use only GEA-generated ZIP backups.
Recovery: restore deleted records, previous versions and unfinished drafts. Restore parent worlds before dependent records. Review potential duplicates manually; no automatic merging.
Settings: inspect storage estimates, persistent storage status, integrity and synthetic benchmarks. Benchmarks do not alter the live archive and do not measure permanent database writes. Storage persistence is browser-dependent.

LIMITATIONS AND DATA OWNERSHIP
Local-only database; no shared imperial server or cross-device sync. Browser data can be cleared or evicted. Transfer between devices by backup. Reference lists are editable starter catalogues, not exhaustive. PDF uses A4 portrait and a single detailed style. Original images are retained; large real-photo archives are not comprehensively benchmarked. Keep regular backups. No anti-AI restrictions added.

Security hardening: nested archive validation, recovery validation, safer record action arguments, CSV formula neutralisation. Invalid imports are rejected before database replacement. Keep backups.

RESOURCE CATALOGUE UPDATE
71 predefined resources. Existing custom and archived entries are preserved. Includes deposits, gases, biological materials and selected planetary collectibles. Not all are orbital scan deposits.

Star systems: independent catalogue, colour, spectral code, configuration, system properties, CSV and backup support.

REGISTRATION SHORTCUTS
Star system registration is available directly from Dashboard > Quick registration and Catalogue > Register. Saving or cancelling returns to the Star systems catalogue.

V1.0.3.2: All five registration categories now share a consistent selected-tab highlight and accessible pressed state. No database changes.

Weather registration: biome-filtered dropdown with automatic classification, explicit ambiguous variants and custom weather fallback.

1.0.3.4: Dropdown-first registration, custom values, existing location choices and weather search.

COORDINATES: Explore > Coordinates converts portal glyphs, signed region coordinates and signal booster addresses offline. Planet registration displays derived coordinates automatically. Galaxy is not encoded; valid encoding does not guarantee a reachable system.

Galactic map: select a galaxy, rotate, zoom, filter and inspect registered systems. Conflicting or missing portal coordinates remain unmapped. Vertical scale exaggerated. No exact intra-region star positions.

Version 1.0.4.4: luminous markers, schematic occupied-region outlines, labels, pan mode, focus, coordinate-unit distances and PNG export. Region outlines are not territorial boundaries.

Map location filter: galaxy-specific dropdown grouped by regions and star systems; exact selection, reset on galaxy change.

Camera focus fix: Focus selected locks the camera to the selected system through zoom, rotation and resize. Release focus, manual pan, reset, filter changes or selecting another system unlock it.

 v1.0.4.8: Screen-space marker clusters with selectable system lists; coordinates unchanged.

Regional separation: schematic index-based positions, logarithmic zoom up to 65536x, Regional view button. Actual coordinates unchanged.

1.0.4.8: persistent world-space camera pivot; active focus follows selection; regional view recentres; galaxy change resets camera.

V1.0.4.8: uniform axis scaling, approximate 400 LY cell-centre distances, unknown same-cell stellar distances, schematic position warnings on map and PNG, regional counts, prefixed signal booster input. Encoded index ranges retained; no exact stellar placement algorithm. No archive schema change.
