# 台帳の雛形

`getstarting/` は私物の台帳で、Git では追跡しない（`.gitignore`）。このフォルダの雛形を `getstarting/` に写し、ファイル名から `.example` を外して使う。

| ファイル | 中身 |
|---|---|
| `4000_series_ic_collection_acquisition_history.json` | 入手履歴（汎用型番ごとの実型番・購入先・メーカー） |
| `4000_series_ic_purchase_plan_normal_or_lower.json` | 購入計画（Commons / Normal / Normal+） |
| `4000_series_ic_purchase_plan_rare.json` | 購入計画（Rare） |
| `4000_series_ic_purchase_plan_maniac.json` | 購入計画（SuperRare / Abolition(R+) / Maniac(SR+)） |
| `4000_series_ic_purchase_wishlist_very_nerd.json` | ウィッシュリスト（ManiacRare(SSR) / VeryNerd(UR)） |
| `4000_series_ic_purchase_wishlist_legendary_nerd.json` | LU 専用ウィッシュリスト（LegendaryNerd(LU)）。該当なしの場合は空配列 `[]` |

入手履歴の `isDIP` は[マスター](../overview/4000_series_ic_overview.json)の同じ汎用型番の値を写す。`null` は QUIP 等のみを表し、外形が未確認ならキーを省略する。[値の定義](../README.md#詳しく)を参照。

購入計画とウィッシュリストは、マスターから該当するレア度の要素を写したもの。要素の追加と削除は持ち主が行う。

## 配置の雛形

必要な雛形だけを `getstarting/` にコピーし、ファイル名から `.example` を外します。既存ファイルは上書きせず、実データは入れません。サブフォルダと真贋記録の置き場所は[共通の保存ルール](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/ledger-storage.md)に従います。
