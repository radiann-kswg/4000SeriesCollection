"""マスターと出典から分類・収集状況・型番別の入口を生成する。既定は差分検査。"""
import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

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


def validate_guide(name, guide):
    if not isinstance(guide, dict) or not isinstance(guide.get("Note"), str) or not guide["Note"].strip():
        raise ValueError(f"{name} 資料の要点が空")
    confidence = guide.get("Confidence")
    if type(confidence) is not int or not 85 <= confidence <= 100:
        raise ValueError(f"{name} 読み取り信頼度を確認")
    pages = guide.get("Pages")
    if not isinstance(pages, dict) or not pages or any(
            not label.strip() or type(n) is not int or n < 1 for label, n in pages.items()):
        raise ValueError(f"{name} PDFの項目名とページ番号を確認")
    printed = guide.get("PrintedPages", {})
    if not isinstance(printed, dict) or any(
            n not in {str(p) for p in pages.values()} or not isinstance(value, str) or not value.strip()
            for n, value in printed.items()):
        raise ValueError(f"{name} 印刷ページとPDFページの対応を確認")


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
            if "ReadingGuide" in s:
                validate_guide(name, s["ReadingGuide"])
    for item in items:
        pn = item["PartNumber"]
        if item.get("FakeCaution") is not None and not isinstance(item["FakeCaution"], bool):
            raise ValueError(f"{pn} FakeCaution は true、null、false のいずれかを指定")
        if type(item["Verified"]) is not bool:
            raise ValueError(f"{pn} Verified が真偽値でない")
        if item["Verified"] and pn not in index:
            raise ValueError(f"{pn} 照合済みだが出典なし")
        if item["Category"] and not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+", item["Category"]):
            raise ValueError(f"{pn} 分類名を確認")
    return index


def source_lines(source):
    yield (f"{source['Manufacturer']} **`{source['ExactPartNumber']}`**（{source['Package']}） · "
           f"[{source['DocumentId']}]({source['Url']})　{source['Revision']}")
    yield ""
    guide = source.get("ReadingGuide")
    if not guide:
        yield f"参照日 {source['AccessedOn']}"
        yield ""
        return
    links = []
    url = urldefrag(source["Url"]).url
    for label, n in guide["Pages"].items():
        printed = guide.get("PrintedPages", {}).get(str(n))
        location = f"PDF {n} 頁" + (f"、印刷 {printed} 頁" if printed else "")
        links.append(f"[{label}（{location}）]({url}#page={n})")
    yield " · ".join(links)
    yield ""
    yield guide["Note"]
    yield ""
    yield f"参照日 {source['AccessedOn']} · 読み取り信頼度 {guide['Confidence']}%"
    yield ""


STRUCTURE_FIGURES = {
    "4013", "4020", "4027", "4042", "4046", "4052", "4053", "4060", "4093", "4097",
    "4521", "4538", "40102", "40103", "40104", "40105", "40106", "40181", "40182",
}


def pin_lines(pin, source, count):
    pn = pin["part"]
    guide = source["ReadingGuide"]
    n = pin["page"]
    if "url" not in pin and not any(n == page and "端子" in label for label, page in guide["Pages"].items()):
        raise ValueError(f"{pn} 端子図の出典頁を確認")
    names = {}
    for field in pin["pins"].split():
        number, name, role = field.split(":")
        i = int(number)
        if not 1 <= i <= count or i in names or not name:
            raise ValueError(f"{pn} 端子 {number} を確認")
        names[i] = (name, role)
    missing = sorted(set(range(1, count + 1)) - names.keys())
    if missing or not 85 <= pin["confidence"] <= 100:
        raise ValueError(f"{pn} 端子の不足・信頼度を確認")
    variant = pin.get("variant", source["ExactPartNumber"])
    package = pin.get("package", source["Package"])
    if not package.endswith(f"DIP-{count}"):
        raise ValueError(f"{pn} 対象外の外形")
    url = pin.get("url", urldefrag(source["Url"]).url)
    yield "## ピン配置と配線"
    yield ""
    yield f"[![{variant} の端子と配線例。{pin['wires'][0].split('|')[1]}](pinout.png)](pinout.png)"
    yield ""
    yield (f"端子図 · {variant}（{package}） · "
           f"[PDF {n} 頁]({url}#page={n}) · 読み取り信頼度 {pin['confidence']}%")
    if "note" in pin:
        yield ""
        if "url" in pin:
            yield f"{pin['manufacturer']} {pin['document']}（{pin['checked']} 照合）。"
        yield pin["note"]
    yield ""
    yield "<details>"
    yield "<summary>端子名と配線例を文字で読む</summary>"
    yield ""
    yield "端子名は略記。極性、未使用の入力と外付け部品の条件は上記資料で確認する。"
    yield ""
    for wire in pin["wires"]:
        ids, text = wire.split("|")
        if not text or any(names[int(i)][1] == "nc" for i in ids.split(",")):
            raise ValueError(f"{pn} 配線例を確認")
        yield f"- {ids.replace(',', ', ')} 番　{text}"
    yield ""
    for start in range(0, len(names), 5):
        yield "　".join(f"{i} `{names[i][0]}`" for i in sorted(names)[start:start + 5]) + "<br>"
    yield ""
    yield "</details>"
    yield ""


def outputs(items, sources, base=ROOT):
    rows = json.loads(read(ROOT / "docs/design/pinouts.json"))
    pinouts = {r["part"]: r for r in rows}
    pending = json.loads(read(ROOT / "docs/design/pinout_pending.json"))
    if len(rows) != len(pinouts) or pinouts.keys() & pending.keys():
        raise ValueError("端子図の型番の重複")
    with_notes = set()
    groups = defaultdict(list)
    status = []
    usage = ["# 型番別の配線チェック", "",
             "型番から実型番ごとの端子、動作例、電気特性や時間条件を開く。項目名のリンクは資料の該当ページを指す。",
             "PDF が先頭で開く場合は表示した PDF 頁に移動する。データブックには印刷頁も併記した。",
             "「動作例」から配線前の照合記録と実機での確認状況を参照できる。", "",
             "## 端子図の読み方", "",
             "型番を開き「ピン配置と配線」の図を選ぶと拡大できる。切欠きを上にした上面図で、左上が 1 番。"
             "配線例の英字は端子を探す目印。同じ英字の端子同士をつなぐ意味はない。図の下で文字版を開ける。", "",
             "[4051](parts/4051/4051.md) ではチャネル番号と物理端子番号を区別する。"
             "[4008](parts/4008/4008.md) のように動作例と端子図で外形が違う場合は、"
             "端子図の実型番と資料を先に確かめる。[4062](parts/4062/4062.md) は DIP・QUIP の図を掲載していない。", "",
             "レア度の根拠は[ゲート28件](../work-in-progress/2026-12-12_gates_rarity.md)と"
             "[残り112件](../work-in-progress/2026-12-12_rarity.md) · [供給状況による再評価](../work-in-progress/2026-12-16_rarity-lifecycle.md)を参照。", ""]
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
            page += [f"{item['Description']} · {item['Units']} 回路 · {item['Pins']} ピン", ""]
            packages = "、".join(s["Package"] for s in refs)
            pcb.append(f"| [{pn}](../usage/parts/{pn}/{pn}.md) | {desc} | {packages} |")
        page += ["## データシートと動作条件", ""]
        for source in refs:
            page.extend(source_lines(source))
        if not refs:
            page += ["個別PDFは未登録。", ""]
        if refs and item["Verified"]:
            if pn in pending:
                page += ["## ピン配置と配線", "", pending[pn], ""]
            else:
                page.extend(pin_lines(pinouts[pn], refs[0], item["Pins"]))
        record = base / "usage/parts" / pn / "verification.md"
        if record.is_file():
            with_notes.add(pn)
            # 同じフォルダの照合記録から公開用の動作例だけを取り込む。
            _, start, rest = read(record).partition("## 使いどころ\n")
            example, end, _ = rest.partition("## 資料と照合する項目")
            if start and end:
                page += [start.strip(), "", example.strip(), ""]
            page += ["[配線前の照合記録・未確認項目](verification.md)", ""]
        else:
            page += ["[照合記録の雛形](../../checklist.md)をこのフォルダにコピーして記録する。", ""]
        page += ["## 関連資料", ""]
        if pn in STRUCTURE_FIGURES:
            page += [f"[{pn} の構造図と解説](https://github.com/radiann-kswg/4000SeriesStructure/blob/main/parts/{pn}.md)", ""]
        related = item.get("CompatiblePartNumbers")
        if related:
            page += ["74系の対応候補　" + "、".join(related) + "（置換可否は個別に照合）", ""]
            if item.get("CompatibilityNotes"):
                page += [item["CompatibilityNotes"], "",
                         f"[端子・電源の比較資料](../../../work-in-progress/2026-12-12_compatibility.md#{pn}--{related[0]})", ""]
        page += ["[レア度調査](../../../work-in-progress/2026-12-12_rarity.md) · "
                 "[ゲート類の調査](../../../work-in-progress/2026-12-12_gates_rarity.md)", "",
                 "このページは自動生成。動作例は資料に基づく期待結果を示す。配線前に現物の実型番と使用条件を照合する。"]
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
