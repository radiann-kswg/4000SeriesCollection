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

ファイルは、必要なものだけを `getstarting/` にコピーし、ファイル名から `.example` を外します。既存ファイルは上書きしません。

| コピー先（`getstarting/` 内） | 用途 |
|---|---|
| `.wip/` | 非公開の台帳作業ログ |
| `.temp/` | 使用済みパッチ・一時退避 |
| `photo-check/` | 実物照合の JSON・写真・閲覧資料 |
| `rarity-evidence/` | レア度査定の根拠 JSON |
| `4000_series_ic_unacquired_fake_caution.json` | 日付なしで使い続ける未入手品の真贋記録 |

サブフォルダは必要になったときにローカル側に作成します。この公開用の雛形に実データは入れません。詳しくは[共通の保存ルール](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/ledger-storage.md)を参照してください。
