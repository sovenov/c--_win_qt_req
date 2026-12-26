# Компоненты для разработки на C++ и Qt под Windows

[English](README.md) · [Файлы, размеры и SHA-256](sdk/manifest.json) · [Права и происхождение](sdk/NOTICE.md)

Этот репозиторий дополняет скиллы [`cpp_qt_win_skills`](https://github.com/sovenov/c--_win_qt_skills). Скачивайте только недостающие файлы. Для обычного приложения на x64 подойдёт `x64-desktop-shared`. Для одного EXE без отдельных библиотек Qt и Visual C++ выберите `static`, для программной отрисовки — `software`. Версия строго **Qt 5.15.19 Open Source**, MSVC v143, Release, Schannel, ревизия `2026.12-r1`. По умолчанию Visual Studio и Windows SDK предоставляет разработчик.

## Версия 1.0.0

Скиллы 1.0.0 закрепляют полный SHA коммита в `assets/repository.json`. Можно опустить `-Source` и использовать этот адрес после выбора способа установки. Независимые версии CMake, Ninja и Linguist указаны в манифесте. Для переводов на x64 выполните `.\sdk\Setup.ps1 -Component linguist` в этом репозитории и используйте `sdk\tools\linguist`. Передавайте каталоги, файлы C++ или .ui напрямую. Поддержка QML и обработка .pro в комплект не входят. [Порядок обновления и доверие к пакетам](SECURITY.ru.md).

## Получить только недостающие файлы

Выполните первую команду в папке проекта скиллов. Если `Requirements.Ready` равно `true`, подготовка завершена. Запускайте вторую команду только при выборе установки из этого репозитория. Она сверит SHA-256 каждого выбранного файла с манифестом скилла.

```powershell
.\sdk\Doctor.cmd
.\sdk\Setup.cmd -InstallMissing -Source https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0
```

Для одного пакета замените `-InstallMissing` на `-Component ninja` или другое имя из таблицы. Для автономного EXE с программной отрисовкой добавьте `-Graphics Software -Linkage Static` к обеим командам при автоматическом выборе пакетов.

## Локальная копия и ручная установка

1. Начните со `sdk\Doctor.cmd` в проекте скиллов или `scripts\Check-Environment.ps1` в скопированном скилле. Если окружение готово, ничего не скачивайте.
2. При локальной копии поместите папку `c--_win_qt_req` или `c++_win_qt_req` рядом с проектом скиллов или задайте `CPP_QT_WIN_REQ`. Из проекта скиллов выполните `.\sdk\Setup.cmd -InstallMissing` после выбора способа установки.
3. Для получения без клонирования сохраните нужный файл по прямой ссылке в таблице. Сохраните структуру путей из манифеста, например `sdk/packages/ninja.zip`. Для ручной распаковки с проверкой нужны только выбранные файлы, доверенные [Setup.ps1](sdk/Setup.ps1) и [manifest.json](sdk/manifest.json) в `sdk`. Команды из корня этого репозитория можно запускать по отдельности.

```powershell
.\sdk\Setup.ps1 -Component ninja
.\sdk\Setup.ps1 -Component x64-software-static
.\sdk\Setup.ps1 -Component qtbase,qttools -Destination D:\QtSDK
```

Ссылки в таблице ведут к файлам версии `v1.0.0`. Для полной копии используйте `git clone https://github.com/sovenov/c--_win_qt_req.git "c++_win_qt_req"`. Проверьте доверие к источнику скрипта и манифеста. Соблюдайте политику выполнения PowerShell. При ошибке сверки не запускайте полученные программы. Проверьте источник или используйте новый каталог.

| Пакет | Назначение | Размер, МиБ |
|---|---|---:|
| [`cmake`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/packages/cmake.zip) | CMake 3.31.10 и CTest | 18.914 |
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
| [`qtbase`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qtbase-everywhere-opensource-src-5.15.19.tar.xz) | Официальные исходники qtbase | 49.199 |
| [`qttools`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qttools-everywhere-opensource-src-5.15.19.tar.xz) | Официальные исходники qttools | 8.465 |
| [`patch`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/sources/qtbase-5.15.19-software.patch) | Изменения для программной отрисовки | 0.002 |
| [`series`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/security/series.json) | Список исправлений | 0.011 |
| [`security`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/security/qtbase.patch) | Изменения qtbase | 0.101 |
| [`notices`](https://raw.githubusercontent.com/sovenov/c--_win_qt_req/v1.0.0/sdk/NOTICES.zip) | Уведомления и лицензии | 0.223 |

## Использование и проверка

`cmake` включает CTest. Исходники и материалы по лицензиям доступны отдельно для пересборки и поставки. Для повторного использования отдельной папки задайте `$env:CPP_QT_WIN_SDK='D:\QtSDK'` в процессе разработки. `.\sdk\Setup.ps1 -All -VerifyOnly` проверяет полную локальную копию. `python -B -m unittest discover -s tests -v` проверяет структуру и содержимое архивов.

Установите MSVC v143 и Windows SDK удобным способом, например через Visual Studio Installer с компонентами разработки на C++. Также можно подключить собственный разрешённый комплект через `CPP_QT_WIN_MSVC` либо `sdk\ms`. В Git нет установщиков Microsoft и личных файлов. Если автоматическая настройка недоступна, подготовьте нужные компоненты вручную и повторите диагностику.

## Личная переносимая папка

На лицензированном компьютере с Python и установленными средствами сборки изучите [условия](sdk/NOTICE.md). Укажите путь к основному проекту в `CPP_QT_WIN_SKILLS`, если он не находится рядом под именем `c++_win_skills` / `c--_win_qt_skills`. Для собственных разрешённых устройств выполните `.\sdk\Export-Toolchain.ps1 -ForOwnBuildDevices`, затем `.\sdk\Test-Toolchain.ps1`. Переносите `sdk\ms` отдельно и проверьте его на целевом компьютере. Команда `python tools/pack_private.py .local/ms-private.zip --for-own-build-devices` сохраняет только этот личный компонент. Не публикуйте его. Сборка через готовые пакеты не требует Python.
