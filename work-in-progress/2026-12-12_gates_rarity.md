# ゲート類 28 型番のレア度

## 目的

[ゲート類 28 型番の照合](2026-12-12_gates_verification.md)で機能を確かめた 28 型番に、7400SeriesCollection と同じ 9 区分でレア度を付ける。

## 変更点

- `overview/4000_series_ic_overview.json`: 28 型番の `Rarity` を埋めた（`Commons` 8、`Normal` 19、`Normal+` 1）。

## 根拠にしたもの

- メーカーの供給状態: TI の各データシート末尾の PACKAGE OPTION ADDENDUM にある PDIP 品（E 品）の Status（2026-12-12 取得の PDF。資料番号は表の列）。
- 販売店の取り扱い: DigiKey の製品一覧 3 頁を 2026-12-12 にブラウザで開き、TI の PDIP 品の行にある在庫数と Product Status を読んだ（検索語 `CD40 PDIP`）。在庫数は参照時点の値で、メーカーのライフサイクルとは別。同じ実型番に行が複数ある場合は、最初に在庫のあった行の値を書いた。
- **販売店は 1 社だけ。2 社目との照合は未照合。** TI 以外のメーカー（onsemi・Nexperia・ST・東芝など）の現行品の有無も未照合。国内の小口の店は見ていない。

## 判定の決め方（作業者の判断）

- `Commons`: TI の PDIP 品が Active で、DigiKey の在庫が 2,000 個以上あり、2 入力ゲート・インバータ・バッファの基本品であるもの。
- `Normal`: TI の PDIP 品が Active で、DigiKey に在庫があるもの（上以外）。
- `Normal+`: 在庫はあるが、メーカーの状態が新規設計非推奨（NRND）のもの。

在庫数のしきい値と「基本品」の線引きは作業者が置いたもので、7400SeriesCollection の同種の型番との読み合わせはしていない。

## 調査結果

| 汎用型番 | 機能 | レア度 | 確認した実型番と資料 | TI の PDIP 品（データシート） | DigiKey の表示（2026-12-12） | URL |
| --- | --- | --- | --- | --- | --- | --- |
| `40x01` | 4回路2入力NORゲート | `Commons` | TI `CD4001BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4001b)（2003-08 改訂） | Active | Active、8,894 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x02` | 2回路4入力NORゲート | `Normal` | TI `CD4002BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4002b)（2003-08 改訂） | Active | Active、1,024 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x09` | 6回路反転バッファ/レベル変換（アンバッファ） | `Normal` | TI `CD4009UBE`（PDIP-16）、[SCHS020C](https://www.ti.com/lit/gpn/cd4009ub)（2003-10 改訂） | Active | Active、215 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x10` | 6回路非反転バッファ/レベル変換 | `Normal` | TI `CD4010BE`（PDIP-16）、[SCHS020C](https://www.ti.com/lit/gpn/cd4010b)（2003-10 改訂） | Active | Active、1,205 個 | [一覧](https://www.digikey.com/en/products/filter/logic/buffers-drivers-receivers-transceivers/704) |
| `40x11` | 4回路2入力NANDゲート | `Commons` | TI `CD4011BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4011b)（2003-09 改訂） | Active | Active、12,295 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x12` | 2回路4入力NANDゲート | `Normal` | TI `CD4012BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4012b)（2003-09 改訂） | Active | Active、1,907 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x19` | 4回路AND/ORセレクトゲート | `Normal` | TI `CD4019BE`（PDIP-16）、[SCHS029C](https://www.ti.com/lit/gpn/cd4019b)（2003-10 改訂） | Active | Active、2,337 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x23` | 3回路3入力NANDゲート | `Normal` | TI `CD4023BE`（PDIP-14）、[SCHS021D](https://www.ti.com/lit/gpn/cd4023b)（2003-09 改訂） | Active | Active、2,607 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x25` | 3回路3入力NORゲート | `Normal` | TI `CD4025BE`（PDIP-14）、[SCHS015C](https://www.ti.com/lit/gpn/cd4025b)（2003-08 改訂） | Active | Active、669 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x30` | 4回路XORゲート | `Normal` | TI `CD4030BE`（PDIP-14）、[SCHS035C](https://www.ti.com/lit/gpn/cd4030b)（2003-09 改訂） | Active | Active、580 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x41` | 4回路正相/逆相出力バッファ（アンバッファ） | `Normal` | TI `CD4041UBE`（PDIP-14）、[SCHS039C](https://www.ti.com/lit/gpn/cd4041ub)（2003-09 改訂） | Active | Active、389 個 | [一覧](https://www.digikey.com/en/products/filter/logic/buffers-drivers-receivers-transceivers/704) |
| `40x48` | 機能切替式の拡張可能8入力ゲート（3状態出力） | `Normal` | TI `CD4048BE`（PDIP-16）、[SCHS045C](https://www.ti.com/lit/gpn/cd4048b)（2003-10 改訂） | Active | Active、876 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x49` | 6回路反転バッファ/レベル変換（アンバッファ） | `Commons` | TI `CD4049UBE`（PDIP-16）、[SCHS046L](https://www.ti.com/lit/gpn/cd4049ub)（2026-02 改訂） | Active | Active、9,947 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x50` | 6回路非反転バッファ/レベル変換 | `Commons` | TI `CD4050BE`（PDIP-16）、[SCHS046L](https://www.ti.com/lit/gpn/cd4050b)（2026-02 改訂） | Active | Active、2,983 個 | [一覧](https://www.digikey.com/en/products/filter/logic/buffers-drivers-receivers-transceivers/704) |
| `40x68` | 8入力NAND/ANDゲート | `Normal` | TI `CD4068BE`（PDIP-14）、[SCHS053C](https://www.ti.com/lit/gpn/cd4068b)（2003-09 改訂） | Active | Active、816 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x69` | 6回路インバータ（アンバッファ） | `Commons` | TI `CD4069UBE`（PDIP-14）、[SCHS054E](https://www.ti.com/lit/gpn/cd4069ub)（2019-01 改訂） | Active | Active、6,416 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x70` | 4回路XORゲート | `Commons` | TI `CD4070BE`（PDIP-14）、[SCHS055E](https://www.ti.com/lit/gpn/cd4070b)（2003-09 改訂） | Active | Active、2,867 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x71` | 4回路2入力ORゲート | `Commons` | TI `CD4071BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4071b)（2003-08 改訂） | Active | Active、7,026 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x72` | 2回路4入力ORゲート | `Normal` | TI `CD4072BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4072b)（2003-08 改訂） | Active | Active、1,328 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x73` | 3回路3入力ANDゲート | `Normal` | TI `CD4073BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4073b)（2003-09 改訂） | Active | Active、1,781 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x75` | 3回路3入力ORゲート | `Normal` | TI `CD4075BE`（PDIP-14）、[SCHS056D](https://www.ti.com/lit/gpn/cd4075b)（2003-08 改訂） | Active | Active、950 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x77` | 4回路XNORゲート | `Normal` | TI `CD4077BE`（PDIP-14）、[SCHS055E](https://www.ti.com/lit/gpn/cd4077b)（2003-09 改訂） | Active | Active、1,562 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x78` | 8入力NOR/ORゲート | `Normal+` | TI `CD4078BE`（PDIP-14）、[SCHS059C](https://www.ti.com/lit/gpn/cd4078b)（2003-09 改訂） | NRND | Active、728 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x81` | 4回路2入力ANDゲート | `Commons` | TI `CD4081BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4081b)（2003-09 改訂） | Active | Active、18,255 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x82` | 2回路4入力ANDゲート | `Normal` | TI `CD4082BE`（PDIP-14）、[SCHS057C](https://www.ti.com/lit/gpn/cd4082b)（2003-09 改訂） | Active | Active、4,028 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |
| `40x85` | 2回路2ワイド2入力AND-OR-インバートゲート | `Normal` | TI `CD4085BE`（PDIP-14）、[SCHS060C](https://www.ti.com/lit/gpn/cd4085b)（2003-09 改訂） | Active | Active、1,326 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x86` | 拡張可能4ワイド2入力AND-OR-インバートゲート | `Normal` | TI `CD4086BE`（PDIP-14）、[SCHS061C](https://www.ti.com/lit/gpn/cd4086b)（2003-09 改訂） | Active | Active、1,941 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters-multi-function-configurable/770) |
| `40x93` | 4回路2入力NANDシュミットトリガ | `Normal` | TI `CD4093BE`（PDIP-14）、[SCHS115D](https://www.ti.com/lit/gpn/cd4093b)（2003-09 改訂） | Active | Active、439 個 | [一覧](https://www.digikey.com/en/products/filter/logic/gates-and-inverters/705) |

## 気づいた点

- `40x78`: TI のデータシートでは `CD4078BE` が NRND。DigiKey の一覧には TI の `CD4078BE` が 2 行あり、片方は Active で在庫 728 個、もう片方は Obsolete で在庫なしだった。メーカーの状態を優先して `Normal+` にした。
- `40x93`: 基本的なシュミットトリガ NAND だが、TI の PDIP 品の在庫は 439 個で、しきい値に届かないため `Normal` にした。他メーカー品を照合すれば上がる可能性がある。
- Harris 名義の行（Rochester Electronics 扱い）はどの型番も在庫なしで Obsolete の表示だった。判定には使っていない。

## 残課題

- 2 社目の販売店と、TI 以外のメーカーの現行品の照合。
- `40x00` は機能が未照合のため、レア度も付けていない。
- 残り 112 型番のレア度。
