# 4000SeriesCollection

CMOS 4000 シリーズの型番から、小口での入手性、メーカー資料、配線の確認先を探せます。**[型番一覧を開く](usage/index.md)**

![汎用型番から機能・レア度・資料・74系の対応品をたどる](docs/design/images/collection_features.png)

## どこから調べるか

| 目的 | 入口 |
|---|---|
| 型番や機能で探す | [型番別ページの一覧](usage/index.md) · [分類別JSON](overview/categories/) · [マスター](overview/4000_series_ic_overview.json) |
| レア度の根拠を見る | [ゲート類28件](work-in-progress/2026-12-12_gates_rarity.md) · [残り112件](work-in-progress/2026-12-12_rarity.md) |
| 実型番から資料を探す | [収集状況](datasheets/4000_series_ic_datasheet_collection_status.json) · [出典・版・SHA-256](datasheets/datasheet_sources.json) |
| 配線を確認する | [照合記録の雛形](usage/checklist.md) · [40x11の例](usage/parts/40x11/40x11.md) |
| 展示基板を準備する | [型番とパッケージ](pcb-demo/index.md) · [KiCad の雛形](pcb-demo/README.md) |
| 構造資料や仮想ICの開発状況を見る | [7400SeriesStructures](https://github.com/radiann-kswg/7400SeriesStructures)（別リポジトリ。4000系の各型番への対応は個別に確認） |
| 個人の入手履歴を付ける | [台帳の雛形](getstarting.example/README.md) |

2026-12-12 の初回調査で **140型番** にレア度を記入し、116型番に個別PDFの出典を登録しました。機能・分類・回路数・ピン数を照合したのは28型番です。残り112型番は[未照合の一覧](overview/categories/_unverified.json)にあります。未照合の参考分類、回路数、ピン数は[英語版Wikipediaの一覧](https://en.wikipedia.org/wiki/List_of_4000-series_integrated_circuits)が出発点です。配線や電気特性は別途確認が必要です。

## 型番とレア度

番号の先頭2桁の後に `x` を入れ、メーカーや世代が違う品をまとめます。

| 汎用型番 | 実型番の例 | 型番別ページ |
|---|---|---|
| `40x11` | CD4011BE、HEF4011BP、MC14011BCP | [4011](usage/parts/40x11/40x11.md) |
| `45x11` | CD4511BE、MC14511BCP | [4511](usage/parts/45x11/45x11.md) |
| `40x106` | CD40106BE、HEF40106BP | [40106](usage/parts/40x106/40x106.md) |

レア度は[7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection)と同じ[9区分](AGENTS.md#レア度の調べ方)です。4000系の実品を少量で入手できるかで評価します。メーカーの供給状態が未照合の判定は暫定です。在庫と価格は変動します。

74HC4051 などの74系品は姉妹リポジトリが管理します。対応候補は双方の `CompatiblePartNumbers` に記録しています。同番号でも機能・端子・定格が異なることがあり、例えば4061は対応に含めていません。

![40x02 と 74x4002 を例にした互換番号の相互参照と、予定しているサブモジュールの向き](docs/design/images/series7400_link.png)

## データの更新と検査

Python 3.10 以降でリポジトリのルートから実行します。通常の検査と一覧生成には標準ライブラリだけを使います。

```sh
python scripts/check_overview.py
python scripts/sync_collection.py
python -m unittest discover -s scripts -v
```

7400側の作業コピーが隣にある場合は、互換番号を両方向から検査できます。

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

[作業規則](AGENTS.md)に従ってマスターと出典を編集し、`python scripts/sync_collection.py --apply` で分類別JSON、収集状況、型番別ページ、usageとpcb-demoの目次を更新します。引数なしでは差分を表示します。手書きの配線記録は型番別ページの隣に `verification.md` として残します。分類が変わっても `usage/parts/{汎用型番}/` は移動しません。

<details>
<summary>メーカー資料の取得とページの目視確認</summary>


```sh
python scripts/check_datasheet_sources.py --part 40x11 --download
python scripts/check_datasheet_sources.py --part 40x11 --cached
```

引数なしでは出典の形式を検査します。`--download` はPDF形式とSHA-256を照合し、一致した資料だけを `datasheets/.cache/` に保存します。版や付録の更新でハッシュが変わった場合は差を調べてから出典を更新してください。収集状況は出典に登録した実型番と発行元の一覧です。各端末のダウンロード状況は `--cached` で検査します。

ページの目視確認には任意で PyMuPDF を使えます。

```sh
python -m pip install pymupdf
python scripts/check_datasheet_sources.py --part 40x11 --cached --page 1
```

</details>

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [ROLEPLAY-LICENSE.md](ROLEPLAY-LICENSE.md) にあります。
