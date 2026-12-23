# VI-003 · Technical review guide

**Baseline** [ooldersje/galactic-exploration-archive at e71ae57](https://github.com/ooldersje/galactic-exploration-archive/tree/e71ae575c55afcf0a5e90a7591f2b5febdaa9fe7). All line references below refer to the proposed index.html. No build step. The application remains a single offline-capable HTML file with separate shell assets.

## Review and reproduce

Use a clean local copy of that revision with its parent available in Git. From that copy, run the following using the extracted bundle path. Skip applying if reviewing the already modified development tree.

~~~sh
git apply --check /path/to/VI-003.patch
git apply /path/to/VI-003.patch
python tests/run.py --baseline
python tests/run.py
~~~

See tests/README.md for dependencies and exit semantics. VI-003.patch contains every source, documentation and test change including new files. Readable.diff.txt is for inspection only. Long encoded artwork is omitted and some function boundaries are split, so its line counts are unsuitable for applying. The original/ scripts are the VI-002 probes supplied for provenance. Use the consolidated runner for assertions. The six files at the release ZIP root are the complete distribution. SHA256SUMS.txt identifies them, the ZIP and the patch. The patch applied to a fresh archive of the audited revision and all nine resulting files matched the working tree byte for byte.

## H1 · Write protocol and recovery

At 215 openDB requests generation 2 of the same GEA-v01 database. The archive store and state key remain unchanged. Version 1 connections must close before migration. Old clients explicitly opening version 1 cannot subsequently write. An old client can still write while the upgrade is waiting, so finish work and close old windows first. Migration adds an independent recovery store. A read transaction returns archive, revision token and copy count together. There is no eager database rewrite.

At 283 save captures a snapshot per input. A single read/write transaction compares the stored revision with the caller's expected token. It either writes snapshot plus new random token together or writes only an isolated recovery copy. Same-window queued input reserves the preceding token synchronously. Failure breaks the chain, preventing queued writes from succeeding against an unexpected predecessor. This handles tabs and installed windows sharing this origin and browser profile. It does not synchronise devices. The approach trades extra full-state cloning and local storage for conservative recovery.

At 325 commit checks relationships, locks interaction during submission and replaces the in-memory state only after successful persistence. Display failure is reported separately. General and site drafts (498 and 191) use the same guard as direct saves and discard. The central path covers normal restore (583), master (735), references, presets, demo changes, record edits, trash, history and stellar metadata. Replacement and incoming-preference restores also save the previous snapshot. Deletion keeps the edit draft. The archive keeps its existing draft keys and pending photo arrays.

At 342 watchEditor records stellar and weather fields separately because these are outside the v1 discovery draft schema. At 383 showCopies offers export, review and explicit deletion. Resuming a conflicting discovery draft saves a recovery copy of the current archive first. Review fields against the latest record before submitting. Reopening an editor starts a new draft and retains its source copy. Ordinary exports exclude local copies. Full archives and photographs can consume substantial storage. When a write fails, keep the tab open and download the emergency JSON. A storage failure cannot guarantee recovery after forced termination.

## H2 · Import policy

At 674 masterPlan validates input, orders dependencies and resolves lunar and discovery parent IDs before checking for equality. Only a matching ID with equal fields including photo arrays counts as an automatic repeat. Field order does not matter. A divergent record with a reused ID can be retained under a deterministic copy ID derived from its ordered fields after remapping. In the unlikely event of a conflicting generated identity, planning stops before commit. Repeat imports with the same choices avoid multiplying copies.

At 638 reviewMatch exposes each candidate and differing fields with photo previews. Keep both is first and is the noninteractive planner default. Use existing explicitly skips the incoming observation and maps children to the existing ID. Escape or Cancel aborts the plan. Users may need to repeat link decisions on later imports. A final graph check blocks incompatible links. Candidate keys are heuristics, so nonmatches are retained. No automatic field-by-field overwrite occurs.

Master scope includes non-demo discoveries, new system keys, new weather references and new catalogue labels. Reference IDs are local and collisions get fresh IDs. Local labels and stellar metadata prevail on matching keys. Personal draft/history/trash/preset transfer remains a full-restore operation. Review both parent and child decisions. Old standalone merger and remote distribution behaviour were not tested.

## M1 · Graph invariants

At 243 graphIssues builds an ID map and checks each active edge. Only a moon may reference a lunar host. Its host must be a non-orbiting planet in the same normalised galaxy, region and system. Legacy missing planet body is accepted for hosts. Moons without a known parent remain allowed. World-level discoveries can link to a planet or moon. Space and system tools follow system rules. Restricting edges to these levels rules out cycles without recursion. validateArchive (562), save, commit and integrityCheck (618) share the checks. Detached trash and history are checked against active records when restored. Invalid old graphs are flagged at startup, without automatic data deletion. Export first and correct the indicated links before retrying. Several unrelated invalid edges may require repairing a copy of the entire backup.

## PWA and deployment controls

The version in the header, README and sw.js cache suffix is 1.0.9. sw.js lines 1–7 keep the scoped cache prefix, reload the shell during installation and clear older scoped caches on activation. Manifest, icons, scope and origin identifiers are unchanged. The update button waits for known writes and image reads and guards against unexported storage failures in the new client. Future shell changes must bump the worker cache version. The distribution is local, with no deployment started. Approval and hosted smoke testing remain separate decisions.
