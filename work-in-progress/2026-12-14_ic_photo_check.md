# 2026-12-14 IC の型番と現物の照合手順

## 目的と変更点

写真の重複、未撮影、未着、真贋の保留を区別するため、`AGENTS.md` に「IC の型番と現物の照合」を追加した。実型番は B・UB・Other に区別し、74 系の実品は 7400SeriesCollection で扱う。非公開の照合表で使う三値と公開マスターの資料確認を区別した。台帳、雛形、マスター、サブモジュールは変更していない。

## 検証

- `codex debug prompt-input` の出力に照合手順と三値判定が含まれることを確認した。
- `git check-ignore getstarting/4000_series_ic_collection_acquisition_history.json` で非公開台帳の除外を確認した。
- `git diff --check` で空白エラーなし。

## 残課題

4000 系の台帳には 7400 系の集計ツールを適用できない。今回の範囲は手順の登録であり、4000 系の自動集計や台帳移行は行っていない。
