# usage の比較図 3 枚

## 目的

型番ごとの `operation.png` では見えにくい、似た型番の違いを同じ向き・同じ段階で比べる図を[図の読み方](../docs/design/usage.md)に載せる。

## 変更点

- `docs/design/images/` に `usage_display_latch.png`（4511 と 4026）、`usage_switch_path.png`（4051・4052・4053）、`usage_shift_capture.png`（4014 と 4021）を追加。
- `docs/design/usage.md` に「似た型番を並べて比べる」を足し、`docs/design/images/README.md` の一覧に 3 枚を加えた。
- 図は 7400SeriesCollection の `scripts/make_usage_comparisons.py` が描く。作図の詳細、根拠、キャンバスの版は [7400 側の作業ログ](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-13_usage_comparison_figures.md)にある。

## 描いた内容と根拠

各型番の `usage/parts/<番号>/verification.md` の「操作と期待結果」と `scripts/usage_diagrams.txt` の該当行。実型番は TI の `CD4511BE`・`CD4026BE`・`CD4051BE`・`CD4052BE`・`CD4053BE`・`CD4014BE`・`CD4021BE`。本文に無い値（4014 の取込み前の各段、シフト後の第 1 段）は「—」とし、ピン番号と待ち時間は描いていない。

## 実行コマンド

7400SeriesCollection 直下で `python scripts/make_usage_comparisons.py`。このリポジトリでは次を実行した。

```text
python scripts/sync_collection.py
python -m unittest discover -s scripts
git diff --check
```

## 検証結果

- 3 枚とも 2256 px 幅。画像を開いて文字の重なりと切れが無いことを確認した。
- `sync_collection.py` は終了コード 0、単体テスト 11 件合格、`git diff --check` は指摘なし。マスター、型番別ページ、照合記録は変更していない。

## 残課題

- 照合記録の動作例を変えたときに、比較図との食い違いを機械で見つける検査は無い。読み合わせて作り直す。