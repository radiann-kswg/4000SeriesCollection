# リポジトリの骨組みの作成

## 目的

CMOS 4000 シリーズの実品を、7400SeriesCollection とは別のリポジトリで管理する（2026-12-12 ユーザー決定）。7400SeriesCollection に登録済みの `74x40nn`／`74x4010n`（28 件）とは互換番号で相互に参照する。

## 変更点

- `AGENTS.md`・`CLAUDE.md`・`SOUL.md`・`LICENSE`・`ROLEPLAY-LICENSE.md`・`README.md`・`.gitignore` を置いた。規則は 7400SeriesCollection の `AGENTS.md` から、このリポジトリに当てはまる部分を書き直したもの。
- `overview/4000_series_ic_overview.json` に 140 型番を登録した。出発点は英語版 Wikipedia [List of 4000-series integrated circuits](https://en.wikipedia.org/wiki/List_of_4000-series_integrated_circuits)（2026-09-04 時点の写しを 2026-12-12 に参照）の表で、写したのは番号・分類欄・回路数・ピン数だけ。内訳は 4000〜4099 が 82、4500 番台が 31、4724 が 1、40100 番台が 24、40200 番台が 2。**一次資料とは未照合**で、全要素が `Verified: false`、`Category`・`Description`・`Description_JP`・`Rarity` は空。
- 7400SeriesCollection のマスターで `CompatiblePartNumbers` に 4000 の番号を持つ 27 件を、こちらの `CompatiblePartNumbers` に `74x…` の形で写した。`74x4061` は同じ番号の 4061 と機能が違う（7400SeriesCollection の 2026-12-08 の調査記録）ため対応に入れていない。
- `scripts/check_overview.py`（形の検査と互換番号の突き合わせ）と、台帳の雛形 `getstarting.example/` を置いた。

## 実行コマンド

```sh
python3 scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

## 検証結果

- 140 件（照合済み 0 件）、形の誤り 0 件。
- 7400 側との対応は 27 組が一致、片側だけの対応は 0 件。

## 残課題

- 140 型番の機能説明・分類・回路数・ピン数を、メーカーのデータシートかデータブックで照合して `Verified` を `true` にする（分類ごとに分けて進める）。
- レア度を 7400SeriesCollection と同じ水準で調べ、調査記録を `work-in-progress/` に残す。
- 4061・4046・40105 など、74 系品と違いのある型番の `CompatibilityNotes` を一次資料に基づいて書く。
- Wikipedia の一覧に無い型番（メーカー独自の 4000 番台）を対象にするかを決める。
- 分類別の JSON（`overview/categories/`）、データシートの参照情報（`datasheets/datasheet_sources.json`）、使用例（`usage/`）は未作成。
- 7400SeriesCollection 側: `series4000/` へのサブモジュール追加、互換番号の検査の組み込み、README と `AGENTS.md` の追記。GitHub でのリポジトリ作成と push の後に行う。
- 7400SeriesStructures 側: 4000B の構造解説（バッファ付きと UB の違い、入力保護、74HC との比較）の追加。
