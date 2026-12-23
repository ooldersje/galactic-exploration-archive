# Local GEA regression suite

Use a checkout with the audited revision and its parent in Git history. No Git credentials, app accounts or production data are needed at runtime. From the repository root, use Python 3.11+ with a local Chromium binary on PATH. The reference run used Playwright 1.62.0 and Debian Chromium 156.0.8078.79. An example for a new virtual environment follows.

~~~sh
python3 -m venv /tmp/gea-tests
/tmp/gea-tests/bin/python -m pip install playwright==1.62.0
/tmp/gea-tests/bin/python tests/run.py --baseline
/tmp/gea-tests/bin/python tests/run.py --original
/tmp/gea-tests/bin/python tests/run.py
~~~

If system Chromium is absent, install Playwright Chromium with the same interpreter using `-m playwright install chromium`. Run commands separately. A nonzero exit means a failed assertion, a browser error or an interrupted run. A completed run ends in TOTAL. The baseline has four known failures. The candidate retains the L1 invalid PNG check as a real failure. Do not suppress it when comparing results.

The default command runs the 38 audit assertions plus targeted checks. The first switch serves the audited Git blobs for the original checks. The second runs only those checks on the working tree. The full run also switches a loopback server from the exact old shell to the working tree and applies an actual service-worker update. A temporary directory holds only shell assets. Fresh contexts, synthetic records, the repository icon as a photo and an older writer from Git replace private data. External requests are blocked. Do not run against a public URL.

The runner drives buttons, dialogs and file inputs and calls app functions for fixture preparation, controlled failure injection and database inspection. Test profile data is disposable. Timing output varies by host. Add cases using check(name, condition, evidence) and keep the first 38 cases stable.
