# Windows C++ and Qt development packages

[Русский](README.ru.md) · [Paths, sizes and SHA-256 digests](sdk/manifest.json) · [Terms and provenance](sdk/NOTICE.md)

This repository complements [`cpp_qt_win_skills`](https://github.com/sovenov/c--_win_qt_skills). Obtain only missing files. For a typical x64 application select `x64-desktop-shared`. For a single EXE with embedded Qt and Visual C++ runtime select `static`. For CPU raster graphics select `software`. All kits use **Qt 5.15.19 Open Source** with MSVC v143, Release, Schannel and revision `2026.12-r1`. Developers supply the Microsoft tools separately.

## Release 1.0.0

Skills 1.0.0 pin a full commit SHA in `assets/repository.json`. Omit `-Source` to use this default after selecting repository setup. The manifest versions CMake, Ninja and Linguist independently. For translations on x64 run `.\sdk\Setup.ps1 -Component linguist` in this checkout and use `sdk\tools\linguist`. Pass directories, C++ or .ui files directly. QML and .pro helpers are excluded. [Update and trust policy](SECURITY.md).

## Get only the missing files

Run the first command from the skills repository. If `Requirements.Ready` is `true`, setup is complete. Use the second command only when you choose this repository as the source. It checks each selected file against the SHA-256 in the skill's manifest.

```powershell
.\sdk\Doctor.cmd
.\sdk\Setup.cmd -InstallMissing -Source https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0
```

For one package replace `-InstallMissing` with `-Component ninja` or another key from the table. For automatic selection of a single software-rendered EXE add `-Graphics Software -Linkage Static` to both commands.

## Local checkout and manual setup

1. Start with `sdk\Doctor.cmd` in the skills project or `scripts\Check-Environment.ps1` in a copied skill. A ready environment needs no downloads.
2. For a local checkout place `c--_win_qt_req` or `c++_win_qt_req` beside the skills project or set `CPP_QT_WIN_REQ`. From the skills project run `.\sdk\Setup.cmd -InstallMissing` after selecting this setup option.
3. To avoid cloning, download individual raw files using the table. Preserve the paths in the manifest such as `sdk/packages/ninja.zip`. For verified manual extraction get just these files, trusted [Setup.ps1](sdk/Setup.ps1) and [manifest.json](sdk/manifest.json) under `sdk`. Run individual commands from this repository root.

```powershell
.\sdk\Setup.ps1 -Component ninja
.\sdk\Setup.ps1 -Component x64-software-static
.\sdk\Setup.ps1 -Component qtbase,qttools -Destination D:\QtSDK
```

The table links directly to files in `v1.0.0`. For a full checkout use `git clone https://github.com/sovenov/c--_win_qt_req.git "c++_win_qt_req"`. Trust the script and manifest independently. Respect managed execution policies. On a hash error, avoid running the files. Check the source or use a fresh destination.

| Package | Contents | MiB |
|---|---|---:|
| [`cmake`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/cmake.zip) | CMake 3.31.10 and CTest | 18.914 |
| [`ninja`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/ninja.zip) | Ninja 1.13.2 | 0.298 |
| [`linguist`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/linguist-5.15.19.zip) | lupdate + lrelease 5.15.19 · x64 · C++ / .ui | 3.616 |
| [`x64-desktop-shared`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x64-desktop-shared.zip) | Qt 5.15.19 · x64 · Desktop · Shared | 27.465 |
| [`x64-desktop-static`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x64-desktop-static.zip) | Qt 5.15.19 · x64 · Desktop · Static | 53.009 |
| [`x64-software-shared`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x64-software-shared.zip) | Qt 5.15.19 · x64 · Software · Shared | 24.714 |
| [`x64-software-static`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x64-software-static.zip) | Qt 5.15.19 · x64 · Software · Static | 47.425 |
| [`x86-desktop-shared`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x86-desktop-shared.zip) | Qt 5.15.19 · x86 · Desktop · Shared | 23.934 |
| [`x86-desktop-static`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x86-desktop-static.zip) | Qt 5.15.19 · x86 · Desktop · Static | 43.203 |
| [`x86-software-shared`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x86-software-shared.zip) | Qt 5.15.19 · x86 · Software · Shared | 21.497 |
| [`x86-software-static`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/x86-software-static.zip) | Qt 5.15.19 · x86 · Software · Static | 38.412 |
| [`qtbase`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qtbase-everywhere-opensource-src-5.15.19.tar.xz) | Original qtbase source | 49.199 |
| [`qttools`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qttools-everywhere-opensource-src-5.15.19.tar.xz) | Original qttools source | 8.465 |
| [`patch`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qtbase-5.15.19-software.patch) | Software graphics changes | 0.002 |
| [`series`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/security/series.json) | Security series | 0.011 |
| [`security`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/security/qtbase.patch) | qtbase security changes | 0.101 |
| [`notices`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/NOTICES.zip) | Notices and licence texts | 0.223 |

## Use and verify

`cmake` includes CTest. Sources and notices can be selected independently for rebuild and distribution. For a separate destination set `$env:CPP_QT_WIN_SDK='D:\QtSDK'` in the development process. `.\sdk\Setup.ps1 -All -VerifyOnly` checks all local files. `python -B -m unittest discover -s tests -v` checks archive structure and contents.

Install MSVC v143 and Windows SDK through your preferred channel such as Visual Studio Installer with the C++ workload. Alternatively use your authorized private bundle via `CPP_QT_WIN_MSVC` or `sdk\ms`. Microsoft installers and private files are excluded from Git. When automatic setup is unavailable, supply missing tools manually and repeat diagnostics.

## Private portable toolchain

On a licensed build machine with Python and installed tools review the [terms](sdk/NOTICE.md). Set `CPP_QT_WIN_SKILLS` if the skills checkout is not a sibling named `c++_win_skills` / `c--_win_qt_skills`. Only for your own authorized build devices run `.\sdk\Export-Toolchain.ps1 -ForOwnBuildDevices` and `.\sdk\Test-Toolchain.ps1`. Transfer `sdk\ms` separately and verify on the destination PC. `python tools/pack_private.py .local/ms-private.zip --for-own-build-devices` packages only this private component. Keep it private. Building with prepared packages requires no Python.
