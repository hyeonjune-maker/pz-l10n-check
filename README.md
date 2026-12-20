# pz-l10n-check

[![CI](https://github.com/hyeonjune-maker/pz-l10n-check/actions/workflows/ci.yml/badge.svg)](https://github.com/hyeonjune-maker/pz-l10n-check/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Check a Project Zomboid Build 42 translation before shipping a mod update. The checker reads two flat UTF-8 JSON dictionaries locally. It reports missing keys and changes to numbered placeholders such as `%1` and `%2`. Word order may change, but repeated placeholders must be preserved. Extra target keys are allowed so a patch can add its own messages.

## Try it

Use Python 3.10 or newer. No packages, game installation or network access are needed for this example.

```sh
python check.py en.json ko.json
python -m unittest
```

The sample prints `1 source keys, 1 target keys, 0 errors`. Remove one placeholder from a copy of the Korean sample to see a mismatch.

## Check a mod

Run from a directory containing the script and your own files. Substitute the actual paths and prefix.

```sh
python check.py EN/UI.json KO/UI.json --lua client/MyMod.lua --prefix UI_Demo_
```

The optional scan checks literal key names with the supplied prefix. It can match comments and miss dynamically generated keys. It does not run Lua, assess translation quality or verify in-game compatibility. Exit codes are 0 for success, 1 for differences and 2 for input errors, including duplicate keys or a Lua prefix with no matches.

## Field test

[KoreanPrayersFletcher 1.0.2](https://steamcommunity.com/sharedfiles/filedetails/?id=3821354474) shipped on Steam Workshop with **97 new Korean entries** compared with 1.0.1. The checker verified all **530 English keys** across seven Fletcher 0.13.0 JSON files and found no missing keys or numbered placeholder mismatches.

| Fletcher version | Korean translation | Source keys | Missing keys | Placeholder mismatches |
| --- | --- | ---: | ---: | ---: |
| 0.12.0 | 1.0.1 | 459 | 26 | 0 |
| 0.12.0 | 1.0.2 candidate | 459 | 0 | 0 |
| 0.13.0 | 1.0.2 release | 530 | 0 | 0 |

The first check identified 18 missing keys in `IG_UI.json`, two in `Sandbox.json` and six in `UI.json`. After restoring those 26 entries, the translator added 71 more for Fletcher 0.13.0. These checks cover file contents only. In-game rendering still needs separate testing.

A separate scan of [Simply Extraction Korean](https://steamcommunity.com/sharedfiles/filedetails/?id=3823511840) found all 32 distinct `UI_SEK_` references in the Korean dictionary. Both Workshop releases are separate projects. This repository contains no game or mod assets.

## 한국어 사용법

Python 3.10 이상에서 압축을 풀고 다음 명령을 실행하세요. 원본 모드의 영문 파일과 번역본의 같은 이름 파일을 차례로 지정합니다.

    python check.py en.json ko.json
    python check.py EN/UI.json KO/UI.json

missing은 누락된 키, placeholder mismatch는 %1 같은 인수의 번호나 개수가 달라졌다는 뜻입니다. 번역 어순이 바뀌거나 한국어 전용 키가 추가된 경우는 허용합니다. 오류는 [Issues](https://github.com/hyeonjune-maker/pz-l10n-check/issues)에 원본 파일 대신 직접 만든 짧은 예제와 함께 제보해 주세요.

## Reporting a problem

Include the Python version, the command with local paths removed, expected behavior and a minimal invented example. Please omit private logs, full translation files and third-party scripts.

## Related localization work

- [openclaw-windows-ko](https://github.com/hyeonjune-maker/openclaw-windows-ko) — unofficial Korean WinUI localization for the OpenClaw Windows companion app.
- [Korean localization PR #2568](https://github.com/openclaw/openclaw-windows-node/pull/2568) — open pull request for OpenClaw Windows Companion; not yet merged.
