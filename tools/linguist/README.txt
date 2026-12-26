Qt 5.15.19 Open Source translation tools for Windows x64. Qt Company and contributors.
C++ and UI files supported. Pass source files or directories directly. QML and qmake project helpers are excluded.
See licenses/ and the source headers for applicable terms including the Qt GPL exception where specified.
Source, changes, notices and build recipe:
https://github.com/sovenov/c--_win_qt_req/tree/v1.0.0/sdk/sources
https://github.com/sovenov/c--_win_qt_req/tree/v1.0.0/sdk/security
https://github.com/sovenov/c--_win_qt_req/blob/v1.0.0/sdk/NOTICE.md
https://github.com/sovenov/c--_win_qt_req/tree/v1.0.0/tools/linguist
Use Python 3.12+, an x64 MSVC v143 developer shell with Windows SDK, CMake 3.21+ and Ninja.
From the dependency checkout run python tools/linguist/build.py PATH_TO_FRESH_DIRECTORY.
The build uses the x64 Software Static Qt Core archive and original qttools source from this revision.
