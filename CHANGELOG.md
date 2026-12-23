# Galactic Exploration Archive · 1.0.9 release candidate

For Rik Oolders and Velkar Industries · Assignment VI-003
Based on 1.0.8 at `e71ae575c55afcf0a5e90a7591f2b5febdaa9fe7`. Local review build, unpublished.

## What changed

- **Safer saves across windows.** A stale tab can no longer replace a newer archive. Recovery stores the conflicting copy with pending photographs. Reload and inspect it before resuming. A failed storage write offers a JSON download.
- **Master import decisions.** Exact repeats are skipped. Possible matches show field and photo differences. Keep both is first. Use existing explicitly redirects dependent records and omits incoming differences. Cancel stops the import. Same-ID variants receive stable separate identities. New weather and catalogue entries are merged by label and context.
- **Consistent world links.** Imports, edits, recovery and integrity checks use the same active-record rules. A moon can orbit a planet in its system. Discoveries may still belong to a moon. Errors identify the record to correct.
- Stellar and weather editors now keep separate local field copies. Deleting a discovery preserves unfinished edits for recovery after restoring its record.
- New service-worker cache, corrected repository URL and local regression runner. The app keeps the existing visual design, installation identity and schema-1 backup format.

## Upgrade and recovery

1. Finish work in each old tab. Export dated ZIPs before updating. Close all but one window, including installed instances.
2. Check for updates and apply. If prompted, close remaining older windows. Keep site storage intact. Check counts and resume pending drafts under Recovery.
3. Before linking a possible master duplicate, compare photos, location and notes. Keep both when uncertain.
4. Download recovery copies separately. They remain on this browser and consume local storage until removed. A failed save without storage needs immediate export before closing. Stellar and weather JSON field copies serve as manual recovery notes.

**Rollback constraint.** IndexedDB generation 2 blocks legacy writers. Replacing just the HTML with 1.0.8 cannot downgrade the database. Prefer a forward fix. If rollback is necessary, retain the original profile and test an exported compatible backup in a separate clean profile first. Never clear the original database to force a downgrade.

## Known limits

A malformed image labelled as a PNG can still pass the legacy archive check (VI-002 L1). This release does not tighten historical photo acceptance. Browser storage quota, large archives, physical devices, hosted deployment, external merger and live master delivery require separate verification. Real user archives were not used.
