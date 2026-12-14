"""Read-only checks for flat Project Zomboid translation dictionaries."""
import argparse
import json
import re
import sys
from pathlib import Path


def dictionary(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        if not isinstance(value, str):
            raise ValueError(f"expected a string: {key}")
        result[key] = value
    return result


def load(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=dictionary)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    return data


def check(source, target):
    errors = []
    for key, value in source.items():
        if key not in target:
            errors.append(f"missing: {key}")
            continue
        source_placeholders = sorted(re.findall(r"%\d+", value))
        target_placeholders = sorted(re.findall(r"%\d+", target[key]))
        if source_placeholders != target_placeholders:
            errors.append(f"placeholder mismatch: {key}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--lua", type=Path, help="also check key references against target")
    parser.add_argument("--prefix", help="literal Lua key prefix, e.g. UI_Demo_")
    args = parser.parse_args()
    if bool(args.lua) != bool(args.prefix):
        parser.error("provide --lua and --prefix together")
    try:
        source, target = load(args.source), load(args.target)
        errors = check(source, target)
        if args.lua:
            text = args.lua.read_text(encoding="utf-8-sig")
            used = set(re.findall(r"\b" + re.escape(args.prefix) + r"\w+", text))
            if not used:
                raise ValueError("no matching Lua references")
            errors.extend(f"missing Lua key: {key}" for key in sorted(used - target.keys()))
            print(f"{len(used)} distinct Lua keys")
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(source)} source keys, {len(target)} target keys, {len(errors)} errors")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
