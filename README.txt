GALACTIC EXPLORATION ARCHIVE v0.6 — ACULON EMPIRE

1. Export a ZIP backup from your current archive before migrating.
2. Extract this package and upload index.html, manifest.webmanifest, sw.js and both PNG icons to the same directory on a static HTTPS host. Keep the URL stable across updates. No backend required.
3. Open the hosted URL in Chrome on Android. Wait for Offline cache active. Use Install archive if offered, or Chrome menu > Add to Home screen / Install app.
4. Open the installed app and restore your ZIP backup. The hosted origin has separate IndexedDB storage from your downloaded HTML file. Verify records and photos before deleting anything.
5. Close the app, enable airplane mode and reopen. Test search, registration, PDF and ZIP exports. Reopen again to check persistence.
6. For desktop local testing, run python -m http.server 8000 in this directory and open http://localhost:8000. A phone accessing a computer LAN HTTP address is not localhost and normally cannot install.

Updates: upload the complete new release to the same directory. Each release must change the service worker cache version. Reopen online; save work before choosing Apply update. Never clear site data to update. Back up regularly; browser storage can be evicted or cleared. No cloud sync is provided. Hosting serves application files only; archive data stays in browser storage.
