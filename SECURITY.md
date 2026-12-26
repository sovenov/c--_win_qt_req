# Package maintenance

[Русский](SECURITY.ru.md) · [Sources and build recipes](sdk/NOTICE.md) · [Reviewed changes and exclusions](sdk/security/advisories.json)

Obtain the release commit through a channel you trust. Compare the expected commit or SHA-256 independently. An installer and catalog changed together can agree on malicious content. The lock only detects divergence from a trusted copy. For a mirror retain the file paths and hashes. Never bypass a mismatch. Use a fresh directory and compare the release with the companion skill's lock.

Report a suspected package problem privately to the maintainer via GitHub private vulnerability reporting where available. Otherwise request a private channel via a minimal issue without sensitive details. Include the release commit, component, expected and actual digest and sanitized reproduction steps privately.

For a host tool change review the upstream version, terms and input hashes in `tools/package_sdk.py`. Use `python tools/package_sdk.py --tool ninja --update` or `--tool cmake`. For Linguist use `python tools/linguist/build.py .local/new` in an x64 v143 developer shell, then `python tools/package_sdk.py --tool linguist --linguist .local/new/linguist-5.15.19.zip --update`. Use a fresh output directory. Verify the unchanged entries and update the installer lock. A new security revision of Qt requires reviewing the series, rebuilding all eight profiles and rebuilding dependent tools.

Run `.\sdk\Setup.ps1 -All -VerifyOnly` and the repository tests. Once published, pin this exact commit in the skills checkout and check the lock and installer with `tools/sync.py`. Never move published release tags. The patch list has limited scope. It does not guarantee coverage of every vulnerability.
