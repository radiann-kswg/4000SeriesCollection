# 4000 系の動作図と目次

## 目的

照合した動作例で、どの入力を変え、どの出力を見ればよいかを1枚でたどれるようにする。

## 変更点

- [照合記録](2026-12-12_usage.md)のある140型番に `usage/parts/{番号}/operation.png` を追加し、各 `verification.md` の「動作確認」から表示する。出典、適用する実型番、固定条件、未確認項目は本文に残した。
- [描画データ](../scripts/usage_diagrams.txt)はこのリポジトリで管理する。描画は [7400SeriesCollection の共通スクリプト](https://github.com/radiann-kswg/7400SeriesCollection/blob/d3155dce3c2cad6e3540e0fa3b8b5fae35f27b46/scripts/make_usage_diagrams.py) を使う。閲覧に別リポジトリは不要。
- [目次](../usage/index.md)に [4511 の保持例](../usage/parts/4511/verification.md) と[図の読み方](../docs/design/usage.md)を追加。目次の生成とリンクを `scripts/sync_collection.py` と `scripts/test_collection.py` で扱う。

## 実行コマンド

[図の更新手順](../docs/design/usage.md)で書体と Pillow を準備し、4000SeriesCollection 直下で実行する。

```text
python ../7400SeriesCollection/scripts/make_usage_diagrams.py --root . --apply
python ../7400SeriesCollection/scripts/make_usage_diagrams.py --root . --check
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py --cached
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python -m unittest discover -s scripts
```

## 検証結果

- 図140件の再描画差分0件。代表例で [4053 の切替](../usage/parts/4053/verification.md)、[4017 の計数](../usage/parts/4017/verification.md)、[40105 の書込みと読出し](../usage/parts/40105/verification.md)を目視した。[40103](../usage/parts/40103/verification.md) などは内部の計数値を「参考」、零検出を「観測」に分けた。
- 目次の再生成差分なし。ガイド内の画像記法の例がリンクとして検出されたため、説明を文章に変更した。修正後のテスト11件合格。資料キャッシュ140件のエラー0件、74 系との対応27組一致。

## 残課題

図は資料に照合した個別の例。実機での測定、全端子の配線、タイミングの保証は含まない。資料の版や本文の手順を変えたときは、各列の意味を再確認する。比較用の概要図の候補は [7400 側の作業記録](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/work-in-progress/2026-12-12_usage_diagrams.md) に集約する。
