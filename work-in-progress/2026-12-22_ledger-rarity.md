# 4000 入手履歴 v2 と実型番の査定（2026-12-22）

## 目的と変更点

汎用番号のレア度を保ち、完全型番・刻印メーカーごとの入手性を別に表示する。[共通手順](../docs/rarity-appraisal.md)と [JSON Schema の列挙定義](../schemas/rarity.enum.json)を使う。メーカーを特定できないものは保留とし、接頭辞で補完しない。

`getstarting.example/` の入手履歴と手順を v2 に更新。隣の独立した 7400SeriesCollection 作業コピーにある共通スクリプトを使い、この系列のマスター・入手履歴・査定根拠だけを参照する。 私物の台帳・根拠・一覧・退避ファイルは Git 管理外。

## 再現と検査

```sh
python -m unittest discover -s scripts
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python ../7400SeriesCollection/scripts/ledger_rarity.py .
git diff --check
```

- Python 18件合格。マスター140件、74系との互換対応27組が一致。
- 雛形の一時コピーで移行と再実行を確認。実データでの実行は各系列の非公開作業域内に限定した。更新前後で旧項目が一致し、再実行で差分なし。購入計画と公開マスターの更新なし。
- 一覧の表示は emil-design-eng を参照。Chromium で幅320～1440ピクセルの横幅、検索・保留・未査定・未収録・汎用評価との差とクリア動作を確認。

## 残課題

- メーカー、外形、供給状態や小口条件を確認できない場合は保留を維持し、根拠がそろった組ごとに再査定する。掲載在庫の確約、実機動作、現物の真贋は検査対象外。
