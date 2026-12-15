# 2026-12-15　実型番ごとの端子と配線例

## 目的と変更点

図鑑から開く使用例で電源、入力と観測点、信号の向きを照合できるようにした。140 件の端子図を目視し、2,251 端子と配線例を docs/design/pinouts.json に記録した。端子を示す資料リンクを 10 件修正。図では番号と信号名を対応させ、配線例を参照する英字を各線に添えた。英字が同じ端子同士を短絡する意味はない。文字版も同じ記録から生成する。

RCA CD4062AT は File No. 816 の PDF 577・580 頁（印刷 576・579 頁）により T 品の円形 12 端子を採用し、マスターと分類別一覧を修正。従来の 16 は K 品の端子数。CD4057AD は図 9 にある 27 端子に限り、12 番を NC と推定しなかった。

## 再生成と検査

両 Collection を隣り合わせに置く。SVG は 7400SeriesCollection の共通スクリプト、Markdown はこのリポジトリの sync_collection.py で作る。

~~~sh
python ../7400SeriesCollection/scripts/make_pin_diagrams.py --root . --write
python scripts/sync_collection.py --apply
python ../7400SeriesCollection/scripts/make_pin_diagrams.py --root .
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
~~~

140 図と生成物の差分なし。公開データのテスト 14 件成功。私物台帳を参照するテストは除外。74 系との対応は 27 組一致。出典と端子図の頁を 140 件とも照合。

## 残課題

CD4057AD の 12 番は端子表の入手待ち。図は清書前。電源条件、外付け部品、未使用入力は実装する実型番で別途確認する。実機試験は未実施。
