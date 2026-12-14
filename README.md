# pz-l10n-check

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

This code grew out of two Korean localization builds. A local check of Fletcher 0.12.0 against KoreanPrayersFletcher 1.0.1 found 26 missing keys across seven files (18 in IG_UI, 2 in Sandbox and 6 in UI). All 433 shared keys retained their numbered placeholders. A separate reference check found all 32 distinct UI_SEK_ keys from the local Simply Extraction patch in its Korean dictionary.

Related Workshop releases include [KoreanPrayersFletcher](https://steamcommunity.com/sharedfiles/filedetails/?id=3821354474) and [Simply Extraction Korean](https://steamcommunity.com/sharedfiles/filedetails/?id=3823511840). These are separate projects. No game or mod assets are included here.

The local 1.0.2 patch candidate restored those 26 entries. All 459 English keys passed the second check across seven files. This is file-level verification, not an in-game test or a Workshop publication announcement.

## 한국어 사용법

Python 3.10 이상에서 압축을 풀고 다음 명령을 실행하세요. 원본 모드의 영문 파일과 번역본의 같은 이름 파일을 차례로 지정합니다.

    python check.py en.json ko.json
    python check.py EN/UI.json KO/UI.json

missing은 누락된 키, placeholder mismatch는 %1 같은 인수의 번호나 개수가 달라졌다는 뜻입니다. 번역 어순이 바뀌거나 한국어 전용 키가 추가된 경우는 허용합니다. 오류는 [Issues](https://github.com/hyeonjune-maker/pz-l10n-check/issues)에 원본 파일 대신 직접 만든 짧은 예제와 함께 제보해 주세요.

## Reporting a problem

Include the Python version, the command with local paths removed, expected behavior and a minimal invented example. Please omit private logs, full translation files and third-party scripts.
