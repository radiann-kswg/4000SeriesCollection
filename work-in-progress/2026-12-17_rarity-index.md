# レア度の目次同期　2026-12-17

[供給状況の再評価](2026-12-16_rarity-lifecycle.md)が型番ページと分類別 JSON に反映された後も、生成した目次に旧判定が7件残っていた。マスターに合わせて 4033・4078・4522・40117・40160・40194 を Normal、4553 を Abolition(R+) と表示した。README と目次から再評価の記録を参照できるようにした。

## 確認

- `python scripts/sync_collection.py` で目次の差分を再現。`--apply` 後の再検査で差分なし。
- `python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json` で140件と対応27組を確認。7400系743件に現れるレア度の集合と検査用の10区分は一致し、4000系140件はすべてその範囲内。対応品でも流通状況は系列別に評価する。
- `python -m unittest discover -s scripts` で17件合格。今回の更新は表示と参照先のみ。マスターの判定と購入予定は変更していない。

## 残課題

前回の保留品は追加の供給情報が得られた時点で再評価する。
