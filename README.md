<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# 4000SeriesCollection

**CMOS 4000 シリーズ（4000B・4000UB、4500 番台、40100 番台）のロジック IC を、型番ひとつから調べられる収集データベース。** 機能、小口での入手のしやすさ（レア度）、メーカー資料の出典、配線の確認先、同じ番号を引き継いだ 74 系品との対応を、数字だけの汎用型番（4011 など）でつなぎます。**[型番一覧を開く](usage/index.md)**

![汎用型番ひとつから、機能・レア度・資料・配線の確認先・展示基板の準備・74 系の対応品へたどれる](docs/design/images/collection_features.png)

## どこから調べるか

| 目的 | 入口 |
|---|---|
| 型番や機能で探す | [型番別ページの一覧](usage/index.md) · [分類別 JSON](overview/categories/) · [マスター](overview/4000_series_ic_overview.json) |
| レア度の根拠を見る | [ゲート類 28 件](work-in-progress/2026-12-12_gates_rarity.md) · [残り 112 件](work-in-progress/2026-12-12_rarity.md) · [供給状況による再評価](work-in-progress/2026-12-16_rarity-lifecycle.md) |
| 実型番から資料を探す | [収集状況](datasheets/4000_series_ic_datasheet_collection_status.json) · [出典・版・SHA-256](datasheets/datasheet_sources.json) |
| 動作条件を原本で確かめる | [4011 の入力電圧と伝搬遅延](usage/parts/4011/4011.md) · [4053 のオン抵抗と端子表の注意点](usage/parts/4053/4053.md) · [40104 のセットアップ時間](usage/parts/40104/40104.md) |
| 配線を確認する | [照合記録の雛形](usage/checklist.md) · [4011 の例](usage/parts/4011/4011.md) |
| 展示基板を準備する | [設計・再開・検査手順](pcb-demo/SAMPLE_PCBA.md) · [4030 の試作設計](pcb-demo/_carrier/README.md) · [型番とパッケージ](pcb-demo/index.md) · [KiCad の雛形](pcb-demo/README.md) |
| 74 系の対応品を探す | マスターの `CompatiblePartNumbers` · 姉妹リポジトリ [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection) |
| 回路の中身を読む | [`structures/`](https://github.com/radiann-kswg/4000SeriesStructure)（サブモジュール 4000SeriesStructure。4000B / 4000UB の内部構造の図と型番ごとの補足） |
| 個人の入手履歴を付ける | [台帳の雛形](getstarting.example/README.md) |

> **収録状況（2026-12-15）**
>
> | 項目 | 件数 |
> |---|---|
> | 収録している汎用型番 | 140 |
> | レア度を記入した型番 | 140 |
> | 個別資料またはデータブックを登録した型番 | 140 |
> | 機能・分類・回路数・ピン数を一次資料で照合した型番 | 140 |
> | 端子・動作例と、資料の該当ページ・条件を掲載した型番 | 140 |
>
> 照合の記録は[ゲート類 28 件](work-in-progress/2026-12-12_gates_verification.md)、[88 件](work-in-progress/2026-12-12_remaining_verification.md)、[出典を追加した 24 件](work-in-progress/2026-12-12_sourced24_verification.md)、[資料の再取得と該当ページの確認](work-in-progress/2026-12-15_datasheet_guides.md)です。型番の一覧の出発点は[英語版 Wikipedia の一覧](https://en.wikipedia.org/wiki/List_of_4000-series_integrated_circuits)です。数値は記載した実型番と測定条件に限ります。実装前には使用温度・負荷・全端子の処理を原本で確認してください。

## まず試す

Python 3.10 以降で、リポジトリのルートから実行します。標準ライブラリだけで動きます。

```sh
python scripts/check_overview.py
```

マスターの形を検査し、件数（照合済み、レア度あり）を表示します。

回路構造の資料（`structures/`）はサブモジュールです。取得していないときは次を実行します。

```sh
git submodule update --init
```

## 詳しく

<details>
<summary><b>型番の書き方</b></summary>

4000 系のロジック番号は4 桁または 5 桁の数字だけで表します。JSON の `PartNumber` は文字列です。メーカーや世代（A / B / UB）が違う品も同じ番号で引けます。

マスター、分類別 JSON、入手履歴の `isDIP` は、同じ 4000 系番号にどの外形があるかを表します。旧版を含むメーカー資料を確認し、対応する 74 系品の外形は集計に含めません。

| 値 | 意味 |
|---|---|
| `true` | DIP 品がある。PDIP、CDIP、細幅 DIP、DIL を含み、他の外形が併存しても該当 |
| `null` | DIP 品がなく、QUIP などの類似パッケージがある |
| `false` | DIP 品も QUIP などの類似品もない |
| キー省略 | 外形を判定する資料が不足 |

例として `4067` は DIP 品もあるので `true`、`4062` は `false` です。[判定根拠](work-in-progress/2026-12-15_isDIP.md)を参照してください。現物の外形や現在の入手可否は実型番ごとに確認してください。

| 汎用型番 | 実型番の例 | 型番別ページ |
|---|---|---|
| `4011` | CD4011BE、HEF4011BP、MC14011BCP | [4011](usage/parts/4011/4011.md) |
| `4511` | CD4511BE、MC14511BCP | [4511](usage/parts/4511/4511.md) |
| `40106` | CD40106BE、HEF40106BP | [40106](usage/parts/40106/40106.md) |

</details>

<details>
<summary><b>レア度</b></summary>

レア度は [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection) と同じ [10 区分](AGENTS.md#レア度の調べ方)です。4000 系の実品を少量で入手できるかで評価します。メーカーの供給状態が未照合の判定は暫定です。在庫と価格は変動します。

最上位の `LegendaryNerd(LU)` は、個人での入手が `74x508` 並みかそれ以上に難しい品です。[比較記録](work-in-progress/2026-12-13_legendary_nerd.md)と[LU 専用台帳の案内](getstarting.example/README.md)を参照してください。

`FakeCaution` は任意の三値です。`true` は「贋作注意」、`null` は未判定、`false` は「贋作の心配なし」で、キーの省略も未判定です。レア度と独立して扱います。番号に付いた注意は、すべての系列や個体が贋作という判定を意味しません。入手履歴の `false` は購入経路と実型番を照合した入手分だけに適用し、別の出品や番号全体には引き継ぎません。

</details>

<details>
<summary><b>7400 シリーズとの対応</b></summary>

たとえば `4002` に対応する 74 系の汎用型番は `74x4002` です。74HC4051 などの 74 系品は姉妹リポジトリが管理します。対応候補は双方の `CompatiblePartNumbers` に記録しています。4000 側の `CompatibilityNotes` と[27 組の比較資料](work-in-progress/2026-12-12_compatibility.md)で、実型番ごとの端子配置と電源範囲を確認できます。同番号でも機能・端子・定格が異なることがあり、例えば 4061 は対応に含めていません。

![4002 と 74x4002 を例にした互換番号の相互参照とサブモジュールの向き](docs/design/images/series7400_link.png)

7400 側の作業コピーが隣にある場合は、互換番号を両方向から検査できます。

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

</details>

<details>
<summary><b>データの更新と検査</b></summary>

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python -m unittest discover -s scripts -v
```

[作業規則](AGENTS.md)に従ってマスターと出典を編集し、`python scripts/sync_collection.py --apply` で分類別 JSON、収集状況、型番別ページ、usage と pcb-demo の目次を更新します。引数なしでは差分を表示します。手書きの配線記録は型番別ページの隣に `verification.md` として残します。分類が変わっても `usage/parts/{汎用型番}/` は移動しません。

動作条件は出典ごとの `ReadingGuide` に記録します。`Pages` は項目名と PDF の先頭から数えた 1 始まりのページ番号、`PrintedPages` は印刷頁が異なる場合の PDF 頁と印刷頁の対応です。`Note` に試験条件と数値の区別、`Confidence` に読み取り信頼度を記します。動作例は `verification.md` の「使いどころ」から「資料と照合する項目」の直前までを型番別ページにも表示します。どちらを更新したときも再生成してください。

</details>

<details>
<summary><b>メーカー資料の取得とページの目視確認</b></summary>

```sh
python scripts/check_datasheet_sources.py --part 4011 --download
python scripts/check_datasheet_sources.py --part 4011 --cached
```

引数なしでは出典の形式を検査します。`--download` は PDF 形式と SHA-256 を照合し、一致した資料だけを `datasheets/.cache/` に保存します。版や付録の更新でハッシュが変わった場合は差を調べてから出典を更新してください。収集状況は出典に登録した実型番と発行元の一覧です。各端末のダウンロード状況は `--cached` で検査します。

ページの目視確認には任意で PyMuPDF を使えます。`--check-pages` は項目リンクのページ番号が資料の範囲内か調べます。項目と内容の一致は原本で確認してください。

```sh
python -m pip install pymupdf
python scripts/check_datasheet_sources.py --cached --check-pages
python scripts/check_datasheet_sources.py --part 4011 --cached --page 1
```

</details>

<details>
<summary><b>フォルダの構成</b></summary>

```text
4000SeriesCollection/
├── overview/                 # マスター（140 型番）と、分類ごとの一覧
├── datasheets/               # 出典の記録と収集状況（PDF 本体は Git 管理外）
├── usage/                    # 型番別ページ、配線の照合記録の雛形
├── structures/               # 【サブモジュール】回路構造の資料（4000SeriesStructure）
├── pcb-demo/                 # 展示基板（型番とパッケージ、KiCad の雛形、配線済みタイル）
├── docs/design/              # 概要の図
├── scripts/                  # 検査、一覧の生成、出典の確認、テスト
├── getstarting.example/      # 台帳（入手履歴）の雛形。実データの getstarting/ は Git 管理外
├── work-in-progress/         # 作業ログと調査記録
└── AGENTS.md                 # 作業の規則（AI エージェント共通）
```

</details>

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [ROLEPLAY-LICENSE.md](ROLEPLAY-LICENSE.md) にあります。

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。
