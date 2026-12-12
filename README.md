# 4000SeriesCollection

CMOS 4000 シリーズ（4000B・4000UB、4500 番台、40100 番台など）のロジック IC の収集データベース。型番の一覧、機能、入手のしやすさ（レア度）、一次資料の参照先をまとめる。74 系の姉妹リポジトリは [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection)。

> **いまの状態（2026-12-12）**: 骨組みだけ。マスターの 140 型番は英語版 Wikipedia の一覧から番号・分類・回路数・ピン数を写したもので、**一次資料とは未照合**。機能説明とレア度はこれから埋める。

## 構成

| パス | 中身 |
|---|---|
| [`overview/4000_series_ic_overview.json`](overview/4000_series_ic_overview.json) | マスターデータ（汎用型番ごとに 1 要素） |
| [`scripts/check_overview.py`](scripts/check_overview.py) | マスターの形の検査と、7400SeriesCollection との互換番号の突き合わせ |
| [`getstarting.example/`](getstarting.example/README.md) | 台帳（入手履歴・購入計画）の雛形。実データの `getstarting/` は Git 管理外 |
| `datasheets/` | 一次資料の参照情報（URL・資料番号・Revision・参照日）。PDF 本体は置かない |
| [`work-in-progress/`](work-in-progress/) | 作業ログと調査記録 |
| [`AGENTS.md`](AGENTS.md) | 作業の規則（AI エージェント共通） |

## 型番の書き方

汎用型番は、番号の先頭 2 桁の後に `x` を入れる。`x` は系列の世代（A / B / UB）とメーカーの接頭辞の違いを表す。

| 番号 | 汎用型番 | 実型番の例 |
|---|---|---|
| 4011 | `40x11` | CD4011BE、HEF4011BP、MC14011BCP、TC4011BP |
| 4511 | `45x11` | CD4511BE、MC14511BCP |
| 40106 | `40x106` | CD40106BE、HEF40106BP |

## 7400 シリーズとの対応

4000 の番号を引き継いだ 74 系品（`74HC4051` など）は 7400SeriesCollection が `74x4051` として収録する。対応は両方のマスターの `CompatiblePartNumbers` に書く（こちらは `74x4051`、7400 側は `40x51`）。いまは 27 組。

同じ番号でも、機能・端子・電源電圧範囲・出力電流が違うことがある。置き換えるときは実型番の資料で照合する。

```sh
python3 scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

## レア度

7400SeriesCollection と同じ 9 区分（`Commons`／`Normal`／`Normal+`／`Rare`／`SuperRare`／`Abolition(R+)`／`Maniac(SR+)`／`ManiacRare(SSR)`／`VeryNerd(UR)`）を、汎用型番ごとの小口の入手性で付ける。調べ方と記録の形は [`AGENTS.md`](AGENTS.md#レア度の調べ方)。

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [`ROLEPLAY-LICENSE.md`](ROLEPLAY-LICENSE.md)。
