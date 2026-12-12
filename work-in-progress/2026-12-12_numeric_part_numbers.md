# 4000 系の汎用型番を数字だけに統一

## 目的と変更点

メーカーや世代の違いを除いたロジック番号を、74 系の対応品と並べて読めるようにした。マスターの `PartNumber` は 4 で始まる 4 桁または 5 桁の文字列。たとえば `4002` の対応候補は `74x4002` で、対応の有無は両方のマスターで確認する。

- 140 型番について、旧番号の 3 文字目にあった区切りを除いた。マスター・出典・台帳の雛形・文書の番号とリンクを更新し、型番別のディレクトリとファイルを同時に改名した。例は [4011](../usage/parts/4011/4011.md)・[4511](../usage/parts/4511/4511.md)・[4724](../usage/parts/4724/4724.md)・[40103](../usage/parts/40103/40103.md)。
- `scripts/check_overview.py` は文字列の形式と数値順を検査する。旧番号が 7400 側の対応配列に混在していても検出する。`scripts/test_collection.py` に 4 桁・5 桁の混在、旧形式、JSON 数値、逆参照の回帰テストを追加した。
- 分類、出典の収集状況、usage と pcb-demo の目次を同期した。構造資料の型番別 55 頁も同じ番号に改名し、`structures/` の参照先を更新した。

## 検証

```sh
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/check_datasheet_sources.py --cached
python -m unittest discover -s scripts -q
```

移行前の 57f1897 と比較し、マスター、分類別 JSON、出典、収集状況の差分は各要素の `PartNumber` のみ。140 型番すべて照合済み、レア度あり。再同期差分なし。出典 140 件の SHA-256 が一致し、双方向の 27 組と各比較資料へのリンクも一致した。テスト 10 件成功。

## 残課題

概要図の PNG に残る旧表記は、元のアートボードと合わせて更新する。旧 URL を保存している場合はディレクトリ名とファイル名を数字だけの番号に読み替える。
