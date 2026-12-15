# 2026-12-15　実型番ごとの資料と動作条件

## 目的

IC 図鑑の使用例リンクから、動作の手順と、手元の IC を使う前に確認する資料の箇所を同じページで開けるようにする。

## 変更点

- [出典](../datasheets/datasheet_sources.json)の実型番ごとに `ReadingGuide` を追加。全 140 型番に資料内リンクを計 574 件登録した。同じ版の同じページをまとめると 92 種類の PDF の 435 頁に当たる。
- 公開 URL から資料を再取得し、共通のデータブックは同一 URL につき 1 冊を照合した。画像主体の資料はページをレンダリングして表や図を読み、データブックでは印刷頁と PDF 頁を対応させた。読み取り信頼度は旧データブック 88%、画像主体の単品資料など 90%、文字と図を照合できる資料 95%。信頼度は記載した箇所の読取りに対する評価で、電気的な余裕や実機の動作確率を表さない。
- 134 件で従来の SHA-256 と一致。差のある 6 件は同じ版の新旧 PDF の全ページを 100 dpi で比較した。TI の SCHS021D（4011・4012・4023）は PDF 5〜8 頁の梱包付録、onsemi（4008・4572・4584）は PDF 1 頁の供給状況の表示が変化。主要仕様の変更は確認されず、SHA-256 を更新した。PDF と確認用画像は Git 管理外。
- [型番別ページ](../usage/index.md)に、資料の版、ページ別の案内、測定条件や推奨条件の要点を掲載。手書きの照合記録から用途、動作図、端子と操作・期待結果を取り込んだ。実機の確認状況と未確認項目は元の記録に残した。
- ゲートやバッファなど 25 型番は各組の入力と出力のピン番号を整理した。45 型番には 25 ℃ と 85 ℃ の吸い込み電流の最小値を併記した。[4093](../usage/parts/4093/4093.md) には入力接続ごとのしきい値、[4511](../usage/parts/4511/4511.md) には電流による H 出力電圧の違いを追加した。
- [4050](../usage/parts/4050/4050.md) は端子説明と機能表で反転の記述が食い違うため、式と機能表が一致する非反転の動作を採用。[4053](../usage/parts/4053/4053.md) の選択入力は表の番号に重複があり、端子図の番号を明記した。
- [4016](../usage/parts/4016/4016.md)・[4066](../usage/parts/4066/4066.md)・[4067](../usage/parts/4067/4067.md)・[4097](../usage/parts/4097/4097.md) は推奨条件表の脚注が絶対最大定格とも食い違い、脚注の電圧を使用上限に採用しないよう記した。

## 実行コマンドと検証結果

```sh
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/check_datasheet_sources.py --cached --check-pages
python scripts/check_datasheet_sources.py --part 4011 --download --check-pages
git diff --check --ignore-submodules
```

再生成差分なし。マスター 140 件、相互参照 27 組、出典 140 件のハッシュと該当ページ範囲を確認し、エラー 0 件。取得処理はプロジェクトの識別子と PDF の受け入れを明示し、4008・4011・4053・4066 で再確認した。

`scripts/test_collection.py` のうちローカル台帳を扱う 1 件を除く 14 件に合格。全型番でリンク、印刷頁、主な端子、手順、動作図、出典、再生成一致を検査した。公開データの検査は次の方法で再実行できる。

```python
import sys
import unittest

sys.path.insert(0, "scripts")
from test_collection import CollectionTest

tests = unittest.defaultTestLoader.loadTestsFromTestCase(CollectionTest)
suite = unittest.TestSuite(t for t in tests if not t.id().endswith("test_local_plans_are_disjoint_subsets"))
raise SystemExit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
```

## 残課題

実機試験、全端子の配線、全温度・全負荷の保証条件は未確認。別メーカー・世代・外形での適用は各資料で確認する。ページ指定を解釈しない PDF ビューアでは、リンク名の PDF 頁を指定して開く。改版時にはページ番号と本文の両方を再照合する。
