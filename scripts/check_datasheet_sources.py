"""登録済み資料を取得してSHA-256を照合する。PDFはGit管理外に保存する。"""
import argparse
import hashlib
from urllib.parse import urldefrag
from urllib.request import Request, urlopen

from sync_collection import ROOT, load

CACHE = ROOT / "datasheets/.cache"


def verify(data, expected):
    if not data.startswith(b"%PDF-") or hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("PDF形式またはSHA-256が不一致。資料の版と付録の更新を確認してください")


def get_pdf(source, download):
    digest = source["Sha256"]
    cache = CACHE / (digest + ".pdf")
    if download:
        request = Request(urldefrag(source["Url"]).url, headers={
            "User-Agent": "4000SeriesCollection/1.0 (datasheet verification; https://github.com/radiann-kswg/4000SeriesCollection)",
            "Accept": "application/pdf",
        })
        with urlopen(request, timeout=60) as response:
            data = response.read()
        verify(data, digest)
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(data)
    else:
        verify(cache.read_bytes(), digest)
    return cache


def render(path, number):
    import pymupdf

    with pymupdf.open(path) as doc:
        if not 1 <= number <= len(doc):
            raise ValueError(f"ページ範囲は 1〜{len(doc)}")
        target = path.with_suffix(f".p{number}.png")
        doc[number - 1].get_pixmap(dpi=150).save(str(target))
        print(target.relative_to(ROOT))


def verify_pages(source, count):
    for label, number in source.get("ReadingGuide", {}).get("Pages", {}).items():
        if not 1 <= number <= count:
            raise ValueError(f"{label} の PDF {number} 頁が範囲外（全 {count} 頁）")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", help="汎用型番で絞り込む")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--download", action="store_true", help="公開URLから取得")
    mode.add_argument("--cached", action="store_true", help="取得済みのPDFを検査")
    parser.add_argument("--page", type=int, help="指定の1ページをPNGにする（要PyMuPDF）")
    parser.add_argument("--check-pages", action="store_true", help="登録した全リンクのページ範囲を検査（要PyMuPDF）")
    args = parser.parse_args()
    if args.check_pages and not (args.download or args.cached):
        parser.error("--check-pages は --download または --cached を併用")
    if args.page is not None and not (args.part and (args.download or args.cached)):
        parser.error("--page は --part と --download または --cached を併用")
    _, sources = load()
    if args.part and args.part not in sources:
        parser.error("この型番に資料の登録はありません")
    errors = 0
    count = 0
    checked = {}
    lengths = {}
    for pn, refs in sources.items():
        if args.part and pn != args.part:
            continue
        for s in refs:
            count += 1
            if args.download or args.cached:
                try:
                    # 同じデータブックの別ページは、全冊を一度だけ取得・検査する。
                    key = (urldefrag(s["Url"]).url, s["Sha256"])
                    if key not in checked:
                        checked[key] = get_pdf(s, args.download)
                    path = checked[key]
                    if args.check_pages:
                        import pymupdf

                        if path not in lengths:
                            with pymupdf.open(path) as doc:
                                lengths[path] = len(doc)
                        verify_pages(s, lengths[path])
                    print(pn, s["ExactPartNumber"], path.relative_to(ROOT))
                    if args.page is not None:
                        render(path, args.page)
                except (OSError, ValueError, ImportError) as exc:
                    print(pn, s["ExactPartNumber"], exc)
                    errors += 1
    print(f"出典 {count} 件、エラー {errors} 件")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
