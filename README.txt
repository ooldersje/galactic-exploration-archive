GEA v1.0.9 — Archive integrity maintenance

Back up your existing archive before updating. Replace the six files in the existing repository root: https://github.com/ooldersje/galactic-exploration-archive
Keep the existing Pages URL and browser installation. After deployment, open GEA, check for updates, save unfinished work and apply the update.

Before upgrading, save work in every old window, export a dated ZIP and close other GEA windows. Apply the update in one window. If migration waits, finish and close old tabs and installed windows. Do not clear site data. The same GEA-v01 database moves to IndexedDB generation 2. Old v1.0.8 code cannot reopen generation 2. Retain backups and use a forward correction for rollback. ZIP and JSON remain schema 1.

On a save conflict, wait for the recovery message, reload the latest archive and open Recovery. Download the conflict copy and resume the relevant draft. Compare all fields before submitting. If storage fails, export the unsaved JSON before closing. Local conflict copies, stellar and weather editor fields are separate from ordinary ZIPs. Export them individually before removing them or moving devices.

Master review shows candidate differences. Keep both preserves distinct records. Use existing skips incoming fields and photos and links incoming children to the chosen record. Cancel import leaves the archive unchanged. Only matching IDs with identical fields after parent mapping are automatic repeats. The local archive remains authoritative for existing reference labels and stellar keys. Drafts, history, trash and presets are personal and are not imported by master sync. Use full restore for a personal backup.

For development, see tests/README.md and CHANGELOG.md. Only the six release files belong in the distribution.

Includes approved adaptive navigation, landscape and desktop layouts, photographic viewer and widescreen cartography. Original production IndexedDB identifier, master database keys, Cloudflare endpoint, manifest identity and service worker scope retained. No Worker changes required.

Production integration requires live testing: existing records, update notifications, master ZIP sync, offline launch. Chrome Android and desktop tested by user during Alpha 2; Edge, Firefox and Safari remain unverified.


v1.0.7.1: Restore missing cartography workspace CSS and bound fullscreen to viewport; scrollable panels and map-only layout.

 v1.0.7.2: Portrait fullscreen uses natural-height stacked panels and a single scroll container. Landscape and desktop unchanged.


v1.0.7.3: Adds 12 true Exotic weather descriptions, all classified Clear (No storms). Existing archives and restored backups receive missing references automatically; existing records, user-added and archived references, and ZIP schema remain intact. Mega Exotic weather is unchanged.

v1.0.8 — Discovery expansion
Adds crashed starships, space discoveries and multi-tools, including planet-linked and system-linked multi-tools. Updates registration, search, archive views, map associations, reports, backups and master database imports for the new records. Existing production storage and archive schema version are retained. The experimental Steam Deck tracker, extractor and phone connection are not part of this release.

Deployment: back up the archive, replace all six repository-root files, commit, wait for GitHub Pages to redeploy, then open GEA and use Check for updates / Apply update if offered. Verify existing archive records, new discovery registration, ZIP backup and restore, master database notification / import, and offline launch. No change to the database delivery Worker is needed. Old standalone database merger compatibility with the new record types should be checked before processing player submissions containing them.
