# Companion packages

Keep this repository usable for one-file downloads. Check the developer's environment first. Offer the standard installer, manual setup, or agent-assisted preparation of only missing components from this repository. If automated setup fails, report remaining items and point to README.md for manual use.

Keep Qt 5.15.19 Open Source exact. Publish nothing without permission. Track only approved packages and sources listed in sdk/manifest.json. Never commit private toolchains, SDK extractions, test data or raw build trees. Keep the current and Russian README in sync. Verify with sdk/Setup.ps1 -All -VerifyOnly and python -B -m unittest discover -s tests -v. Match the two package locks and the installer shipped with each skill before release.
