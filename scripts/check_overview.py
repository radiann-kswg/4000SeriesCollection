#!/usr/bin/env python3
"""マスター（overview/4000_series_ic_overview.json）の形を検査する。

- PartNumber は `4002`・`4511`・`40103` の形で、重複が無く、番号の昇順に並んでいる
- Rarity は空か、決められた 10 区分のどれか
- isDIP は真偽値または null。外形が未確認ならキーを省略する
- FakeCaution は三値。true は注意が必要、null は未判定、false は注意不要。省略も未判定
- Verified が true の要素は Category・Description・Description_JP が埋まっている（Rarity は別の調査で埋める）
- --crossref に 7400SeriesCollection のマスターを渡すと、互換番号が両側で一致するかを確かめる

使い方（リポジトリのルートで）:
    python3 scripts/check_overview.py
    python3 scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
"""
import argparse
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERVIEW = os.path.join(BASE_DIR, "overview", "4000_series_ic_overview.json")
PLAN_RARITIES = {
    "plan_normal_or_lower": {"Commons", "Normal", "Normal+"},
    "plan_rare": {"Rare"},
    "plan_maniac": {"SuperRare", "Abolition(R+)", "Maniac(SR+)"},
    "wishlist_very_nerd": {"ManiacRare(SSR)", "VeryNerd(UR)"},
    "wishlist_legendary_nerd": {"LegendaryNerd(LU)"},
}
RARITIES = set().union(*PLAN_RARITIES.values())
PART_RE = re.compile(r"4[0-9]{3,4}")


def check(items):
    errors = []
    seen = set()
    previous = -1
    for item in items:
        part = item.get("PartNumber", "")
        if not isinstance(part, str) or not PART_RE.fullmatch(part):
            errors.append(f"{part!r}: PartNumber の形が違う")
            continue
        if part in seen:
            errors.append(f"{part}: 重複")
        seen.add(part)
        if int(part) <= previous:
            errors.append(f"{part}: 番号の昇順になっていない")
        previous = int(part)
        rarity = item.get("Rarity", "")
        if rarity and rarity not in RARITIES:
            errors.append(f"{part}: Rarity {rarity!r} は区分に無い")
        if item.get("FakeCaution") is not None and not isinstance(item["FakeCaution"], bool):
            errors.append(f"{part}: FakeCaution は true、null、false のいずれかを指定")
        if item.get("isDIP") is not None and type(item["isDIP"]) is not bool:
            errors.append(f"{part}: isDIP は true、null、false のいずれかを指定")
        if item.get("Verified"):
            for key in ("Category", "Description", "Description_JP"):
                if not item.get(key):
                    errors.append(f"{part}: Verified なのに {key} が空")
    return errors


def crossref(items, path):
    """7400 側の `4002` と 4000 側の `74x4002` が対になっているかを確かめる。"""
    with open(path, encoding="utf-8") as f:
        seven = json.load(f)
    errors = []
    from_7400 = set()
    for item in seven:
        for other in item.get("CompatiblePartNumbers") or []:
            if not isinstance(other, str) or re.fullmatch(r"4[0-9]x[0-9]{2,3}", other):
                errors.append(f"{item['PartNumber']}: 互換番号の形式を確認 {other!r}")
            elif PART_RE.fullmatch(other):
                from_7400.add((other, item["PartNumber"]))
    from_4000 = set()
    for item in items:
        for other in item.get("CompatiblePartNumbers") or []:
            if other.startswith("74x"):
                from_4000.add((item["PartNumber"], other))
    for pair in sorted(from_7400 - from_4000):
        errors.append(f"7400 側だけにある対応: {pair[1]} → {pair[0]}")
    for pair in sorted(from_4000 - from_7400):
        errors.append(f"4000 側だけにある対応: {pair[0]} → {pair[1]}")
    return errors, len(from_7400 & from_4000)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--crossref", help="7400SeriesCollection のマスター JSON のパス")
    args = parser.parse_args()
    with open(OVERVIEW, encoding="utf-8") as f:
        items = json.load(f)
    errors = check(items)
    verified = sum(1 for item in items if item.get("Verified"))
    rated = sum(1 for item in items if item.get("Rarity"))
    print(f"{len(items)} 件（照合済み {verified} 件、レア度あり {rated} 件）")
    if args.crossref:
        cross_errors, matched = crossref(items, args.crossref)
        print(f"7400 側との対応: 一致 {matched} 組")
        errors += cross_errors
    for error in errors:
        print("NG:", error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
