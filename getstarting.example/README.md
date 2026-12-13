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

購入計画とウィッシュリストは、マスターから該当するレア度の要素を写したもの。要素の追加と削除は持ち主が行う。
