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

## 入手履歴 v2 とレアリティ

入手履歴は配列のまま、各行に `LedgerVersion`（2）と汎用番号の `Rarity`（マスター未収録は省略）を持たせます。実型番別の値は `GottenItemsCheck[実型番].SubRarity[刻印メーカー]` に置きます。値は[共通の列挙値](../schemas/rarity.enum.json)または null です。メーカーごとの差を保ち、未特定分は `(未特定)` をキーにして保留します。

[査定手順](../docs/rarity-appraisal.md)に従い、`getstarting/rarity-evidence/subrarity.json` に査定を記録します。[共通ツール](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/scripts/ledger_rarity.py)と同じフォルダの HTML テンプレートを使います。独立した作業コピーを並べた環境ではこのリポジトリのルートから次を実行します。

```sh
python ../7400SeriesCollection/scripts/ledger_rarity.py .
python ../7400SeriesCollection/scripts/ledger_rarity.py . --apply
python ../7400SeriesCollection/scripts/ledger_rarity.py .
```

最初と最後は差分検査です。更新時は元の入手履歴を退避し、`getstarting/rarity.html` に検索・絞り込みできる非公開の一覧を生成します。購入計画・注文履歴や公開マスターに変更は加えません。
