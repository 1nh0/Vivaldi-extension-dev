# Vivaldi-extension-dev

This repository hosts packaged Arbora CRX releases for Vivaldi and retains the original extension auto-update test project.

## Arbora downloads

Arbora CRX packages will be published as assets on the [Releases page](https://github.com/1nh0/Vivaldi-extension-dev/releases). Choose a release explicitly labelled Arbora and download the CRX for your platform.

For now, Arbora distribution here is limited to CRX release assets. Arbora source code and project documents are maintained elsewhere and are not included in this repository.

The existing `test-0.0.x.crx` packages are auto-update experiments, not Arbora releases. GitHub's automatically generated “Source code” archives contain this repository's files, not Arbora's source code.

## Original auto-update test project

The retained files belong to the throwaway extension used to test CRX auto-update in Windows and Android Vivaldi:

- `src/`: test extension source; its version is set at build time.
- `tools/build_crx.py <version> <key.pem> <owner/repo> <outdir> [tag]`: builds the test extension as a signed CRX3 and generates its update manifest.
- `dist/`: existing test packages and update manifests.
- Test release assets: `test-X.Y.Z.crx` and `updates.xml`.
- Test extension update URL: `https://github.com/1nh0/Vivaldi-extension-dev/releases/latest/download/updates.xml`.

The retained build script packages the test extension only. It does not build Arbora.

Signing keys are kept outside this repository. Updates to an existing extension must use its original signing key to preserve its extension ID.
