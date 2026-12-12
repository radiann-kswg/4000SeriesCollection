# ゲート類 28 型番の照合

## 目的

マスターのうち、英語版 Wikipedia の分類欄が Logic gates の 29 型番について、機能・回路数・ピン数を一次資料で確かめる。レア度の調査の前段。

## 変更点

- `overview/4000_series_ic_overview.json`: 28 型番の `Category`・`Description`・`Description_JP` を埋め、`Verified` を `true` にした。回路数とピン数は Wikipedia から写した値と一致した（食い違い 0 件）。
- `datasheets/datasheet_sources.json`: 28 型番の参照情報（実型番・URL・資料番号・改訂・参照日・sha256）を新設した。
- `scripts/check_overview.py`: `Verified` の条件から `Rarity` を外した（レア度は別の調査で埋める）。件数の表示にレア度の件数を足した。

## 照合した資料

2026-12-12 に TI のサイトから取得した個別データシート 17 冊（PDF は `datasheets/_download/`、Git 管理外）。1 ページ目の表題と機能の要約、パッケージの記載を画像で目視した（読み取り信頼度 90% 以上。表題は大きな活字で、型番と機能名が 1 対 1 に並ぶ）。「TI の PDIP 品」の列は、各データシート末尾の PACKAGE OPTION ADDENDUM にある E 品（PDIP）の Status。

| 汎用型番 | 機能 | 回路数 / ピン数 | 確認した実型番と資料 | TI の PDIP 品 |
| --- | --- | --- | --- | --- |
| `40x01` | 4回路2入力NORゲート | 4 / 14 | TI `CD4001BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4001b)（2003-08 改訂） | Active |
| `40x02` | 2回路4入力NORゲート | 2 / 14 | TI `CD4002BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4002b)（2003-08 改訂） | Active |
| `40x09` | 6回路反転バッファ/レベル変換（アンバッファ） | 6 / 16 | TI `CD4009UBE`（PDIP-16）、[SCHS020C](https://www.ti.com/lit/gpn/cd4009ub)（2003-10 改訂） | Active |
| `40x10` | 6回路非反転バッファ/レベル変換 | 6 / 16 | TI `CD4010BE`（PDIP-16）、[SCHS020C](https://www.ti.com/lit/gpn/cd4010b)（2003-10 改訂） | Active |
| `40x11` | 4回路2入力NANDゲート | 4 / 14 | TI `CD4011BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4011b)（2003-09 改訂） | Active |
| `40x12` | 2回路4入力NANDゲート | 2 / 14 | TI `CD4012BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4012b)（2003-09 改訂） | Active |
| `40x19` | 4回路AND/ORセレクトゲート | 4 / 16 | TI `CD4019BE`（PDIP-16）、[SCHS029C](https://www.ti.com/lit/gpn/cd4019b)（2003-10 改訂） | Active |
| `40x23` | 3回路3入力NANDゲート | 3 / 14 | TI `CD4023BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4023b)（2003-09 改訂） | Active |
| `40x25` | 3回路3入力NORゲート | 3 / 14 | TI `CD4025BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4025b)（2003-08 改訂） | Active |
| `40x30` | 4回路XORゲート | 4 / 14 | TI `CD4030BE`（PDIP-14）、[SCHS035C](https://www.ti.com/lit/gpn/cd4030b)（2003-09 改訂） | Active |
| `40x41` | 4回路正相/逆相出力バッファ（アンバッファ） | 4 / 14 | TI `CD4041UBE`（PDIP-14）、[SCHS039C](https://www.ti.com/lit/gpn/cd4041ub)（2003-09 改訂） | Active |
| `40x48` | 機能切替式の拡張可能8入力ゲート（3状態出力） | 1 / 16 | TI `CD4048BE`（PDIP-16）、[SCHS045C](https://www.ti.com/lit/gpn/cd4048b)（2003-10 改訂） | Active |
| `40x49` | 6回路反転バッファ/レベル変換（アンバッファ） | 6 / 16 | TI `CD4049UBE`（PDIP-16）、[SCHS046L](https://www.ti.com/lit/gpn/cd4049ub)（2026-02 改訂） | Active |
| `40x50` | 6回路非反転バッファ/レベル変換 | 6 / 16 | TI `CD4050BE`（PDIP-16）、[SCHS046L](https://www.ti.com/lit/gpn/cd4050b)（2026-02 改訂） | Active |
| `40x68` | 8入力NAND/ANDゲート | 1 / 14 | TI `CD4068BE`（PDIP-14）、[SCHS053C](https://www.ti.com/lit/gpn/cd4068b)（2003-09 改訂） | Active |
| `40x69` | 6回路インバータ（アンバッファ） | 6 / 14 | TI `CD4069UBE`（PDIP-14）、[SCHS054E](https://www.ti.com/lit/gpn/cd4069ub)（2019-01 改訂） | Active |
| `40x70` | 4回路XORゲート | 4 / 14 | TI `CD4070BE`（PDIP-14）、[SCHS055E](https://www.ti.com/lit/gpn/cd4070b)（2003-09 改訂） | Active |
| `40x71` | 4回路2入力ORゲート | 4 / 14 | TI `CD4071BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4071b)（2003-08 改訂） | Active |
| `40x72` | 2回路4入力ORゲート | 2 / 14 | TI `CD4072BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4072b)（2003-08 改訂） | Active |
| `40x73` | 3回路3入力ANDゲート | 3 / 14 | TI `CD4073BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4073b)（2003-09 改訂） | Active |
| `40x75` | 3回路3入力ORゲート | 3 / 14 | TI `CD4075BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4075b)（2003-08 改訂） | Active |
| `40x77` | 4回路XNORゲート | 4 / 14 | TI `CD4077BE`（PDIP-14）、[SCHS055E](https://www.ti.com/lit/gpn/cd4077b)（2003-09 改訂） | Active |
| `40x78` | 8入力NOR/ORゲート | 1 / 14 | TI `CD4078BE`（PDIP-14）、[SCHS059C](https://www.ti.com/lit/gpn/cd4078b)（2003-09 改訂） | NRND |
| `40x81` | 4回路2入力ANDゲート | 4 / 14 | TI `CD4081BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4081b)（2003-09 改訂） | Active |
| `40x82` | 2回路4入力ANDゲート | 2 / 14 | TI `CD4082BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4082b)（2003-09 改訂） | Active |
| `40x85` | 2回路2ワイド2入力AND-OR-インバートゲート | 2 / 14 | TI `CD4085BE`（PDIP-14）、[SCHS060C](https://www.ti.com/lit/gpn/cd4085b)（2003-09 改訂） | Active |
| `40x86` | 拡張可能4ワイド2入力AND-OR-インバートゲート | 1 / 14 | TI `CD4086BE`（PDIP-14）、[SCHS061C](https://www.ti.com/lit/gpn/cd4086b)（2003-09 改訂） | Active |
| `40x93` | 4回路2入力NANDシュミットトリガ | 4 / 14 | TI `CD4093BE`（PDIP-14）、[SCHS115D](https://www.ti.com/lit/gpn/cd4093b)（2003-09 改訂） | Active |

分類は 7400SeriesCollection の区分に合わせた。AND-OR-インバート（`40x85`・`40x86`）は 74x51・74x64 と同じ `02_nand_and_gates`、セレクトゲート `40x19` は `07_data_selectors_mux_demux`、機能切替式の `40x48` は `99_other` とした。

## 検証結果

- `python3 scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json`: 140 件（照合済み 28 件、レア度あり 0 件）、誤り 0 件、7400 側との対応 27 組が一致。

## 残課題

- `40x00`（3 入力 NOR×2 とインバータ、Wikipedia の記載。未照合）は TI のサイトに個別データシートが無い（`https://www.ti.com/lit/gpn/cd4000b` が 404）。RCA のデータブックなど別の一次資料で照合する。
- 28 型番のレア度は未判定。メーカーの供給状態は上の表のとおり（TI の PDIP 品は `CD4078BE` が NRND、ほかは Active）。販売店の取り扱いを照合してから区分を付ける。TI 以外のメーカー（Nexperia・onsemi・ST・東芝）の供給状態も見る。
- ピン配置・機能表・定格は照合していない。使用例を書くときに実型番ごとに確かめる。
- 7400 側に対応のある型番（`40x02`・`40x49`・`40x50`・`40x72`・`40x75`・`40x78`）の `CompatibilityNotes` は未記入。
