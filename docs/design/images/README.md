# 概要の図

リポジトリの `README.md` に載せる図。見た目は姉妹リポジトリ 7400SeriesCollection と同じ基板風（基板の緑、シルクの白、金の線）。

| ファイル | 内容 |
|---|---|
| `collection_features.png` | 汎用型番 1 つから、機能・レア度・資料・配線の確認先・展示基板の準備・74 系の対応品へたどれること |
| `series7400_link.png` | 7400SeriesCollection との互換番号の相互参照と、サブモジュールの向き |
| `usage_display_latch.png` | 4511 と 4026 の比較。表示の保持と、消灯中の計数 |
| `usage_switch_path.png` | 4051・4052・4053 の比較。選択線を変えたときに替わる経路の数 |
| `usage_shift_capture.png` | 4014 と 4021 の比較。並列入力を取り込む時点 |
| `pcb_demo_flow.png` | 展示基板の準備の順（照合・雛形の複製・部品と配線・一時コピーでの検査と記録）。`pcb-demo/README.md` に載せる |
| `reading_compare_4051.png` | 4051 の動作例（Collection）と構造（4000SeriesStructure）の読み比べ。使用例・機能モデル・構造の 3 枠と、読む順 |

## 作り方

- 幅 1128 px の静的なマークアップを、ヘッドレス Chrome で 2 倍の解像度（幅 2256 px）で撮った PNG。元のマークアップは Claude Design のキャンバス「4000SeriesCollection README 図解」の頁「4000SeriesCollection：全体像」に置いてある（2026-12-14 に共用の「リポジトリ README 図解」から分けた）。
- 図の中の件数（140 型番、27 組）は作った時点の値。マスターを変えて件数が変わったら、図も作り直す。
- `usage_*.png` の3枚は [図の読み方](../usage.md) に載せる比較図。7400SeriesCollection の `scripts/make_usage_comparisons.py` が描く（2026-12-13）。キャンバスのアートボードは DisplayLatch・SwitchPath・ShiftCapture。

- `pcb_demo_flow.png` は旧 `docs/design/collection.svg`（手描きの SVG）の置き換え（2026-12-17）。キャンバスのアートボードは Series4000PcbDemo。同日、`collection_features.png` も展示基板の行（配線済みは 4030 の単体タイル）を直して書き出し直した。
- `reading_compare_4051.png` は [図の読み方](../usage.md) に載せる読み比べの図（2026-12-17 書き出し）。元のマークアップは 7400SeriesCollection のキャンバス「7400SeriesCollection README 図解」の頁「動作例と構造を読み比べる」の ReadCompare4051（2026-12-15 作図）。

## 書体

- 本文: マルミーニャ（x12y12pxMaruMinya）、型番とパス: でんきチップ（x8y12pxDenkiChip）。作者は患者長ひっく（hicc）、どちらも SIL Open Font License 1.1。
- フォントファイルはこのリポジトリに入れていない。画像に描いた字だけを載せている。
