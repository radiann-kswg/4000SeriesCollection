# 2026-12-15　実型番ごとの端子と配線例

## 目的と変更点

図鑑から開く使用例で電源、入力と観測点、信号の向きを照合できるようにした。140 件の資料を調査し、DIP・QUIP に範囲を絞った。DIP の 139 件、2,240 端子と配線例を docs/design/pinouts.json に記録した。端子を示す資料リンクを 10 件修正。図では番号と信号名を対応させ、配線例を参照する英字を各線に添えた。英字が同じ端子同士を短絡する意味はない。文字版も同じ記録から生成する。

RCA CD4062AT は File No. 816 の PDF 577・580 頁（印刷 576・579 頁）により T 品の円形 12 端子を採用し、マスターと分類別一覧を修正。DIP・QUIP の資料は確認できず図を保留し、docs/design/pinout_pending.json に理由を残した。従来の 16 は K 品の端子数。CD4057AD は1973 年 11 月版 File No. 635 の図 2（PDF 1 頁、印刷 273 頁）で全 28 端子を照合。12 番は NC。

## 再生成と検査

両 Collection を隣り合わせに置く。図の PNG は 4000SeriesStructure の pins.png と同じもの（7400SeriesCollection の共通スクリプトで照合）、Markdown はこのリポジトリの sync_collection.py で作る。

~~~sh
python ../7400SeriesCollection/scripts/make_pin_diagrams.py --root . --write
python scripts/sync_collection.py --apply
python ../7400SeriesCollection/scripts/make_pin_diagrams.py --root .
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
~~~

139 図と生成物の差分なし。公開データのテスト 16 件成功。私物台帳を参照するテストは除外。74 系との対応は 27 組一致。DIP 品のうち 8 件は同資料の注文表、4008・4572・4584 は別の資料により外形と端子を確認。19 型番から構造図を参照できる。

## 清書のための再照合

4057 は演算後の外部駆動停止と読出し命令への切替、4061 は番地変更前のチップ選択解除を動作図と配線例に反映。4045・4046・4060・4061・4521・4536 の端子の役割を再照合し、40117 には測定時の注意を加えた。4062 は RCA の 1975・1980・1983 年版で確認した外形がすべて対象外。

## 残課題

4062 の DIP・QUIP 版は確認できていない。Collection の図は Structures の pins.png と同じ清書の PNG。電源条件、外付け部品、未使用入力は実装する実型番で別途確認する。実機試験は未実施。
