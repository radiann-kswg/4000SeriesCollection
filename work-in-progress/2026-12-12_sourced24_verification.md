# 出典を追加した 24 型番の照合

## 目的

[出典の登録](2026-12-12_missing_sources.md)で資料がそろった 24 型番について、機能・回路数・ピン数を一次資料で確かめ、`Category`・`Description`・`Description_JP` を埋める。[ゲート類 28 型番](2026-12-12_gates_verification.md)と[88 型番](2026-12-12_remaining_verification.md)の照合の続きで、これでマスター 140 件がすべて照合済みになる。

## 変更点

- `overview/4000_series_ic_overview.json`: 24 型番の `Category`・`Description`・`Description_JP` を埋め、`Verified` を `true` にした。回路数の訂正 1 件（`40x00` 2→3）。
- `scripts/sync_collection.py --apply` で分類別一覧・型番別ページ・索引を作り直した。分類 `11_error_detection_correction` と `18_carry_generators` が新たに加わった。
- `overview/categories/_unverified.json` を削除した（未照合が 0 件になり、同期で作られなくなったため）。
- `README.md`: 「いまの状態」の照合済みの件数を 116 から 140 に直し、照合記録へのリンクを更新した。

## 照合した資料と方法

`datasheets/datasheet_sources.json` に登録済みの 5 冊（RCA COS/MOS Integrated Circuits 1980-09、Motorola CMOS Integrated Circuits DL-105 1978、CD4006B SCHS017、CD4061A 抜粋、MC14500B Rev. 3。いずれも SHA-256 一致）。各型番の先頭ページを画像で目視し、表題・機能の説明・端子図またはパッケージの記載を確かめた。文字層は見出しの拾い出しにだけ使った。画像だけの資料（CD4006B、CD4061A）と、文字層に誤認がある CD40208B は画像で読んだ。読み取り信頼度は 90% 以上。

| 汎用型番 | 機能 | 回路数 / ピン数 | 分類 | 確認した実型番と資料 |
| --- | --- | --- | --- | --- |
| `40x00` | 2回路3入力NORゲート＋インバータ1回路 | 3 / 14 | `03_nor_or_gates` | RCA `CD4000BE`（PDIP-14）、RCA COS/MOS Integrated Circuits（1980-09） PDF 51 頁 |
| `40x06` | 18段スタティックシフトレジスタ（4段・5段の4区画） | 1 / 14 | `09_registers` | TI `CD4006BE`（PDIP-14）、SCHS017 PDF 1 頁 |
| `40x32` | 3回路シリアル加算器（正論理） | 3 / 16 | `10_arithmetic` | RCA `CD4032BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 147 頁 |
| `40x37` | 3回路AND/ORバイフェーズ対（スプリットフェーズ符号化・復号用） | 3 / 14 | `99_other` | RCA `CD4037AE`（PDIP-14）、RCA COS/MOS Integrated Circuits（1980-09） PDF 521 頁 |
| `40x38` | 3回路シリアル加算器（負論理） | 3 / 16 | `10_arithmetic` | RCA `CD4038BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 147 頁 |
| `40x57` | 4ビット算術論理演算ユニット（ALU、LSI） | 1 / 28 | `10_arithmetic` | RCA `CD4057AD`（CDIP-28）、RCA COS/MOS Integrated Circuits（1980-09） PDF 558 頁 |
| `40x61` | 256ワード×1ビットスタティックRAM | 1 / 16 | `12_memory_storage` | RCA `CD4061AD`（CDIP-16）、CD4061A 抜粋（印刷 383 頁） |
| `40x62` | 200段ダイナミックシフトレジスタ | 1 / 16 | `09_registers` | RCA `CD4062AT`（TO-5-12）、RCA COS/MOS Integrated Circuits（1980-09） PDF 577 頁 |
| `40x95` | ゲート付きJKマスタスレーブフリップフロップ（セット・リセット付き、J・K非反転入力） | 1 / 14 | `05_flipflops_latches` | RCA `CD4095BE`（PDIP-14）、RCA COS/MOS Integrated Circuits（1980-09） PDF 275 頁 |
| `40x96` | ゲート付きJKマスタスレーブフリップフロップ（セット・リセット付き、J・K反転/非反転入力） | 1 / 14 | `05_flipflops_latches` | RCA `CD4096BE`（PDIP-14）、RCA COS/MOS Integrated Circuits（1980-09） PDF 275 頁 |
| `45x00` | 工業用制御ユニット（1ビットプロセッサ） | 1 / 16 | `99_other` | Motorola `MC14500BCP`（PDIP-16）、MC14500B Rev. 3 PDF 1 頁 |
| `45x31` | 12ビットパリティツリー | 1 / 16 | `11_error_detection_correction` | Motorola `MC14531BCP`（PDIP-16）、Motorola CMOS Integrated Circuits DL-105（1978） PDF 517 頁 |
| `45x53` | 3桁BCDカウンタ（出力ラッチ、時分割多重出力） | 1 / 16 | `08_counters` | Motorola `MC14553BCP`（PDIP-16）、Motorola CMOS Integrated Circuits DL-105（1978） PDF 600 頁 |
| `45x54` | 2ビット×2ビット並列2進乗算器 | 1 / 16 | `10_arithmetic` | Motorola `MC14554BCP`（PDIP-16）、Motorola CMOS Integrated Circuits DL-105（1978） PDF 606 頁 |
| `45x80` | 4×4マルチポートレジスタ（3状態出力） | 1 / 24 | `12_memory_storage` | Motorola `MC14580BCP`（PDIP-24）、Motorola CMOS Integrated Circuits DL-105（1978） PDF 664 頁 |
| `40x100` | 32段スタティック左右シフトレジスタ | 1 / 16 | `09_registers` | RCA `CD40100BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 358 頁 |
| `40x101` | 9ビットパリティジェネレータ/チェッカ | 1 / 14 | `11_error_detection_correction` | RCA `CD40101BE`（PDIP-14）、RCA COS/MOS Integrated Circuits（1980-09） PDF 363 頁 |
| `40x104` | 4ビット双方向ユニバーサルシフトレジスタ（3状態出力） | 1 / 16 | `09_registers` | RCA `CD40104BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 373 頁 |
| `40x108` | 4×4マルチポートレジスタ（3状態出力、3-STATE A/B 制御入力） | 1 / 24 | `12_memory_storage` | RCA `CD40108BE`（PDIP-24）、RCA COS/MOS Integrated Circuits（1980-09） PDF 392 頁 |
| `40x162` | 同期プログラマブル4ビット10進カウンタ（同期クリア） | 1 / 16 | `08_counters` | RCA `CD40162BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 409 頁 |
| `40x163` | 同期プログラマブル4ビット2進カウンタ（同期クリア） | 1 / 16 | `08_counters` | RCA `CD40163BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 409 頁 |
| `40x181` | 4ビット算術論理演算ユニット（ALU） | 1 / 24 | `10_arithmetic` | RCA `CD40181BE`（PDIP-24）、RCA COS/MOS Integrated Circuits（1980-09） PDF 420 頁 |
| `40x182` | 桁上げ先見ジェネレータ | 1 / 16 | `18_carry_generators` | RCA `CD40182BE`（PDIP-16）、RCA COS/MOS Integrated Circuits（1980-09） PDF 425 頁 |
| `40x208` | 4×4マルチポートレジスタ（3状態出力、ENABLE A/B 制御入力） | 1 / 24 | `12_memory_storage` | RCA `CD40208BE`（PDIP-24）、RCA COS/MOS Integrated Circuits（1980-09） PDF 434 頁 |

## 判断したこと

- `40x00`: 資料の表題は「Dual 3 Input plus Inverter」。`40x07`（相補対 2 組＋インバータ、回路数 3）にそろえて、インバータも 1 回路と数えて回路数を 3 とした。
- `40x62`: 資料は 12 端子の TO-5（T 接尾辞）と 16 端子のセラミックフラット（K 接尾辞）の両方を挙げている。マスターのピン数 16 は K 品に合うので変えなかった。出典に登録した実型番 `CD4062AT` は 12 端子。
- `40x108` と `40x208`: 機能と端子番号は同じで、出力の制御入力の名前が `3-STATE A/B`（CD40108B）と `ENABLE A/B`（CD40208B）で違う。極性の違いは真理値表まで読んでいないので未確認。CD40108B は資料に MC14580（`45x80`）と端子互換と書かれている。
- 分類は 7400SeriesCollection の番号にそろえ、パリティ（`40x101`・`45x31`）を `11_error_detection_correction`、桁上げ先見ジェネレータ（`40x182`）を `18_carry_generators` にした。同期カウンタ（`40x162`・`40x163`）は `40x160`・`40x161` と同じ `08_counters`。
- `40x37`（バイフェーズ符号化用の AND/OR 対）と `45x00`（1 ビットの制御用プロセッサ）は、既存の分類に合うものがないので `99_other` にした。

## 検証

```sh
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/check_datasheet_sources.py
python -m unittest discover -s scripts -q
```

140 件（照合済み 140 件、レア度あり 140 件）、7400 側との対応 一致 27 組、出典 140 件エラー 0 件、単体テスト 8 件成功、同期差分なし。

## 残課題

- `40x108` と `40x208` の制御入力の極性の違い。
- 配線と電気特性は型番別ページの照合記録で別途確かめる。
