# Vivaldi-extension-dev

Throwaway extension to test CRX auto-update from GitHub releases (Windows and Android Vivaldi).

- `src/` extension source (version is set at build time)
- `tools/build_crx.py <version> <key.pem> <owner/repo> <outdir>` builds a signed CRX3 and `updates-<version>.xml`
- Each release `vX.Y.Z` has `test-X.Y.Z.crx` and `updates.xml` (copy of `updates-X.Y.Z.xml`).
- `update_url`: `https://github.com/1nh0/Vivaldi-extension-dev/releases/latest/download/updates.xml`
- The signing key is NOT in the repo. Keep the same key for every version, or the extension ID changes.
