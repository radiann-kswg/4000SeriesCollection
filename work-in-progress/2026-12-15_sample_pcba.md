# 2026-12-15　4000 系の展示基板を開始

## 目的と変更点

型番別資料と空の KiCad 雛形から、実配線した 4030 単体を分けて収録した。[キャリア](../pcb-demo/_carrier/README.md) と [試験手順](../usage/parts/4030/01_xor_tile.md) から KiCad、実装 BOM、端子仕様を参照できる。マスターの 140 型番中 1 型番に設計があり、[残り 139 型番](../pcb-demo/_carrier/remaining.md) は実型番・外形・電気条件を個別に確認する。

- [東芝 TC4030BP の照合](../usage/parts/4030/verification.md) に基づく 5 V 専用基板。TI CD4030BE の記録を残し、東芝品を別記。入力切替中の浮きを避けるプルダウンと出力電流を抑える LED 直列抵抗を各 15 kΩ にした。電源、8 入力、4 出力の対応は [端子仕様](../pcb-demo/_carrier/pinspec/4030.json) に記録した。
- `scripts/specimen_4030.py` は独立作業コピーの 7400SeriesCollection（検査版 5b0c790）の作図・一覧化関数を使用する。型番、端子仕様、定数、基板データと STEP は 4000 側に置く。サブモジュール参照は変更していない。

## 再現手順と検証結果

[再生成手順](../pcb-demo/_carrier/README.md#再生成) に続けて次を実行した。

```powershell
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

- KiCad 10.0.3 で ERC・DRC（全重大度）・未配線・回路図との不一致は各 0 件。上面実装 33 点で基板、BOM、一覧、接点ネット、ビア穴間隔の検査に合格。表面のシルクと開口を SVG で確認した。同期の差分なし。互換 27 組一致。
- kicad-happy の回路図・基板・突合・熱・EMC 解析を実行。LED 直列抵抗の指摘は、実装する D3・D4・D16・D17 のネットと各 15 kΩ を基板で照合した。基板限定の穴 4 個は取付用と製造用。EMC の GP-001 は 18 件で、GND 面の途切れと帰路、電源配線は試作前にも確認する。熱の採点は対象外。実測値はない。

## 残課題

- [一次資料](../usage/parts/4030/verification.md) は端子図の構造化表示まで確認。東芝 PDF の原図の直接照合、実物との一致、寸法・極性・LED の輝度・入力電圧・過渡波形を確認する。ほかのメーカーや世代への適合は未判定。
- 製造データ、部品在庫、実装回転、見積もり、発注、実機確認は未実施。次の型番には 4030 の定数をそのまま適用しない。
