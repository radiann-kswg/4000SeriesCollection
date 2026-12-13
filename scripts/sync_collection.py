"""マスターと出典から分類・収集状況・型番別の入口を生成する。既定は差分検査。"""
import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from check_overview import BASE_DIR, OVERVIEW, check

ROOT = Path(BASE_DIR)
SOURCES = ROOT / "datasheets/datasheet_sources.json"
STATUS = Path("datasheets/4000_series_ic_datasheet_collection_status.json")
PENDING = "_unverified"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def formatted(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def load():
    items = json.loads(read(OVERVIEW))
    records = json.loads(read(SOURCES))
    errors = check(items)
    for path, data in [(OVERVIEW, items), (SOURCES, records)]:
        if read(path) != formatted(data):
            errors.append(f"{Path(path).name} の書式が不一致")
    if errors:
        raise ValueError("\n".join(errors))
    sources = validate(items, records)
    return items, sources


def validate(items, records):
    index = {}
    parts = {item["PartNumber"] for item in items}
    seen = set()
    for row in records:
        pn = row["PartNumber"]
        if pn not in parts or pn in index or not row["Sources"]:
            raise ValueError(f"{pn} 出典の型番が未登録・重複、または空")
        index[pn] = row["Sources"]
        for s in row["Sources"]:
            for field in ("Manufacturer", "ExactPartNumber", "Package", "DocumentId", "Revision"):
                if not isinstance(s.get(field), str) or not s[field].strip():
                    raise ValueError(f"{pn} {field} が空")
            name = s["ExactPartNumber"]
            if name in seen:
                raise ValueError(f"{name} 出典の実型番が重複")
            seen.add(name)
            url = urlsplit(s["Url"])
            if url.scheme != "https" or not url.hostname:
                raise ValueError(f"{name} 出典URLを確認")
            if not re.fullmatch("[0-9a-f]{64}", s["Sha256"]):
                raise ValueError(f"{name} SHA-256を確認")
            date.fromisoformat(s["AccessedOn"])
    for item in items:
        pn = item["PartNumber"]
        if "FakeCaution" in item and not isinstance(item["FakeCaution"], bool):
            raise ValueError(f"{pn} FakeCaution が真偽値でない")
        if type(item["Verified"]) is not bool:
            raise ValueError(f"{pn} Verified が真偽値でない")
        if item["Verified"] and pn not in index:
            raise ValueError(f"{pn} 照合済みだが出典なし")
        if item["Category"] and not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+", item["Category"]):
            raise ValueError(f"{pn} 分類名を確認")
    return index


def outputs(items, sources, base=ROOT):
    with_notes = set()
    groups = defaultdict(list)
    status = []
    usage = ["# 型番別の配線チェック", "",
             "機能照合は分類・説明・回路数・ピン数が対象。各型番の配線は別途確認する。",
             "「動作例」から、実型番ごとの操作・期待結果・出典・未確認項目を参照できる。実機での確認状況は各記録に記す。",
             "レア度の根拠は[ゲート28件](../work-in-progress/2026-12-12_gates_rarity.md)と"
             "[残り112件](../work-in-progress/2026-12-12_rarity.md)を参照。", ""]
    pcb = ["# 展示基板の準備", "", "[設計手順と雛形](README.md) · [全型番](../usage/index.md)", "",
           "機能を照合した型番から、配線の確認先と出典のパッケージを引ける。設計・製造の可否は未判定。", "",
           "| 型番 | 機能 | 出典にあるパッケージ |", "|---|---|---|"]
    for item in items:
        pn = item["PartNumber"]
        refs = sources.get(pn, [])
        status.append({"PartNumber": pn, "GottenItems_MakerOfDataSheet":
                       {s["ExactPartNumber"]: s["Manufacturer"] for s in refs}})
        category = item["Category"] if item["Verified"] else PENDING
        groups[category].append(item)
        desc = item["Description_JP"] if item["Verified"] else "機能未照合"
        rarity = item["Rarity"] or "未判定"
        page = [f"# {pn}　{desc}", "", f"レア度 **{rarity}** · [全型番](../../index.md) · "
                f"[分類別JSON](../../../overview/categories/{category}.json)", ""]
        if item.get("FakeCaution") is True:
            page += ["**贋作注意**　購入前にメーカー、系列、末尾記号と現物の刻印を照合してください。", ""]
        elif item.get("FakeCaution") is False:
            page += ["**贋作の心配なし**（判定時点の対象に限る）", ""]
        if item["Verified"]:
            page += [item["Description"], ""]
            packages = "、".join(s["Package"] for s in refs)
            pcb.append(f"| [{pn}](../usage/parts/{pn}/{pn}.md) | {desc} | {packages} |")
        related = item.get("CompatiblePartNumbers")
        if related:
            page += ["74系の対応候補　" + "、".join(related) + "（置換可否は個別に照合）", ""]
            if item.get("CompatibilityNotes"):
                page += [item["CompatibilityNotes"], "",
                         f"[端子・電源の比較資料](../../../work-in-progress/2026-12-12_compatibility.md#{pn}--{related[0]})", ""]
        page += ["[レア度調査](../../../work-in-progress/2026-12-12_rarity.md) · "
                 "[ゲート類の調査](../../../work-in-progress/2026-12-12_gates_rarity.md)", "",
                 "## 出典", ""]
        for s in refs:
            page.append(f"- {s['Manufacturer']} `{s['ExactPartNumber']}`（{s['Package']}）"
                        f"[{s['DocumentId']}]({s['Url']})　{s['Revision']}　参照日 {s['AccessedOn']}")
        if not refs:
            page.append("個別PDFは未登録。")
        page += ["", "## 配線前の確認", ""]
        if (base / "usage/parts" / pn / "verification.md").is_file():
            with_notes.add(pn)
            page.append("[使いどころ・動作確認と照合記録](verification.md)")
        else:
            page.append("[照合記録の雛形](../../checklist.md)をこのフォルダにコピーして記録する。")
        page += ["", "このページは自動生成。資料の登録だけでは配線を確定できない。"]
        yield Path(f"usage/parts/{pn}/{pn}.md"), "\n".join(page) + "\n"
    yield STATUS, formatted(status)
    if "4511" in with_notes and (base / "usage/parts/4511/operation.png").is_file():
        usage += ["[図の読み方](../docs/design/usage.md) · [4511 で表示を保持する](parts/4511/verification.md)", "",
                  "[![4511 は入力を 8 に変えても 1 を保持し、保持を解除すると 8 に変わる]"
                  "(parts/4511/operation.png)](parts/4511/verification.md)", ""]
    for category, group in sorted(groups.items()):
        yield Path(f"overview/categories/{category}.json"), formatted(group)
        title = "機能未照合" if category == PENDING else category
        usage += [f"## [{title}](../overview/categories/{category}.json)（{len(group)}件）", "",
                  "| 型番 | 機能または参考分類 | レア度 | 出典数 |", "|---|---|---|---:|"]
        for item in group:
            pn = item["PartNumber"]
            label = item["Description_JP"] if item["Verified"] else item["WikipediaCategory"] or "—"
            note = f" · [動作例](parts/{pn}/verification.md)" if pn in with_notes else ""
            usage.append(f"| [{pn}](parts/{pn}/{pn}.md){note} | {label} | "
                         f"{item['Rarity'] or '未判定'} | {len(sources.get(pn, []))} |")
        usage.append("")
    yield Path("usage/index.md"), "\n".join(usage)
    yield Path("pcb-demo/index.md"), "\n".join(pcb) + "\n"


def sync(base, items, sources, apply=False):
    files = dict(outputs(items, sources, base))
    stale = []
    for path, content in files.items():
        target = base / path
        if target.exists() and read(target) == content:
            continue
        stale.append(path)
        if apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    extra = [p.relative_to(base) for p in (base / "overview/categories").glob("*.json")
             if p.relative_to(base) not in files]
    for path in extra:
        print(f"旧分類を確認してください　{path}")
    for path in stale:
        print("更新" if apply else "要更新", path)
    return bool(extra or (stale and not apply))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="生成対象を更新する")
    args = parser.parse_args()
    raise SystemExit(sync(ROOT, *load(), apply=args.apply))
