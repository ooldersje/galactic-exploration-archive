GEA v1.0.8 — Discovery Expansion

Back up your existing archive before updating. Replace the six files in the existing repository root: https://github.com/ooldersje/galactic-exploration-archive-0.6
Keep the existing Pages URL and browser installation. After deployment, open GEA, check for updates, save unfinished work and apply the update.

Includes approved adaptive navigation, landscape and desktop layouts, photographic viewer and widescreen cartography. Original production IndexedDB identifier, master database keys, Cloudflare endpoint, manifest identity and service worker scope retained. No Worker changes required.

Production integration requires live testing: existing records, update notifications, master ZIP sync, offline launch. Chrome Android and desktop tested by user during Alpha 2; Edge, Firefox and Safari remain unverified.


v1.0.7.1: Restore missing cartography workspace CSS and bound fullscreen to viewport; scrollable panels and map-only layout.

 v1.0.7.2: Portrait fullscreen uses natural-height stacked panels and a single scroll container. Landscape and desktop unchanged.


v1.0.7.3: Adds 12 true Exotic weather descriptions, all classified Clear (No storms). Existing archives and restored backups receive missing references automatically; existing records, user-added and archived references, and ZIP schema remain intact. Mega Exotic weather is unchanged.

v1.0.8 — Discovery expansion
Adds crashed starships, space discoveries and multi-tools, including planet-linked and system-linked multi-tools. Updates registration, search, archive views, map associations, reports, backups and master database imports for the new records. Existing production storage and archive schema version are retained. The experimental Steam Deck tracker, extractor and phone connection are not part of this release.

Deployment: back up the archive, replace all six repository-root files, commit, wait for GitHub Pages to redeploy, then open GEA and use Check for updates / Apply update if offered. Verify existing archive records, new discovery registration, ZIP backup and restore, master database notification / import, and offline launch. No change to the database delivery Worker is needed. Old standalone database merger compatibility with the new record types should be checked before processing player submissions containing them.
