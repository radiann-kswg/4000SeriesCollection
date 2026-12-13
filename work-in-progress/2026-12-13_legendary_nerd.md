# 4000 系の LegendaryNerd(LU) 判定

## 目的と方法

2026-12-13 に Codex の Web 検索で [MMI SN74S508](https://ftpmirror.your.org/pub/misc/bitsavers/components/mmi/_dataBooks/1985_MMI_LSI_Databook_6ed.pdf#page=459)（LSI Databook 第6版、印刷 10-8 / PDF 459）と比較した。基準品はメーカーの注文表を確認できたが、同番号で個人が少数を買える販売情報も、具体的な調達数量も見つからなかった。各実型番と系列名に stock・price・buy・在庫を組み合わせ、店頭表示と業者の取り寄せ表示を区別した。

前日の[ゲート類](2026-12-12_gates_rarity.md)と[その他](2026-12-12_rarity.md)の計140件から、SSR 全4件と廃止品区分の2件を再検索した。残る134件は既存調査を参照した。以下のメーカー資料は[既存の目視記録](2026-12-12_missing_sources.md)および前日の調査に基づく。メーカーの現在の供給状態と日本への個人販売は未照合。74 系の同番号品は数えない。

| 番号 | 機能 | 判定 | メーカー資料・版・外形 | 比較した流通情報 | 参照日 |
|---|---|---|---|---|---|
| 4006 | シフトレジスタ | Abolition(R+) 維持 | TI CD4006BE PDIP-14 [SCHS017、付録 2008-09-18](https://www.mouser.com/catalog/specsheets/cd4006b.pdf#page=5) | [Arcade Parts and Repair](https://www.arcadepartsandrepair.com/store/integrated-circuits/ttl-chips/4006-cmos/) に在庫表示 | 2026-12-13 |
| 4055 | LCD ドライバ | Abolition(R+) 維持 | TI CD4055BE PDIP-16 [SCHS048C、2003-10](https://www.ti.com/lit/gpn/cd4055b) | [DigiKey](https://www.digikey.com/en/products/detail/rochester-electronics-llc/CD4055BE/11541137) に同番号の在庫表示 | 2026-12-13 |
| 4057 | ALU | ManiacRare(SSR) 保留 | RCA CD4057AD CDIP-28 [File 635、1980-09、印刷557 / PDF 558](https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1980_RCA_COS_MOS_Integrated_Circuits.pdf#page=558) | [Pegasus](https://www.pegasus-components.de/en/electronic-parts-list/C?page=70) の検索結果に Available 5 の表示。即納・小売は未確認。掲載先の直接再取得は失敗 | 2026-12-13 |
| 4061 | RAM | ManiacRare(SSR) 維持 | RCA CD4061AD CDIP-16 [CD4061A、改訂記号なし、印刷383 / PDF 1](https://www.cryptomuseum.com/burst/speicher/files/CD4061A_datasheet.pdf) | [Teltec](https://teltec.se/nu/el_sida5.php) に CD4061AD の刻印と単価。品名欄は 4061K で材質にも相違あり。[Surplus Sales](https://www.surplussales.com/items/146446/ic/) は一時販売不可 | 2026-12-13 |
| 4062 | ダイナミックシフトレジスタ | ManiacRare(SSR) 維持 | RCA CD4062AT TO-5-12 [File 816、1980-09、印刷576 / PDF 577](https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1980_RCA_COS_MOS_Integrated_Circuits.pdf#page=577) | [Teltec](https://teltec.se/nu/el_sida5.php) に CD4062A の刻印・機能・単価。末尾 T は未確認 | 2026-12-13 |
| 40100 | 双方向シフトレジスタ | ManiacRare(SSR) 維持 | RCA CD40100BE PDIP-16 [File 980、1980-09、印刷357 / PDF 358](https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1980_RCA_COS_MOS_Integrated_Circuits.pdf#page=358) | [Power Lab](https://powerlab.dz/product-category/composants-eletroniques/composants-actifs/c-integres-logiques/cmos-4000-et-4500-dil/) の取得済み一覧に在庫2の表示。[単品ページ](https://powerlab.dz/product/cd40100be-cmos-32-stage-static-left-right-shift-register/)では当該商品の購入操作を確認できず、現数は未確認 | 2026-12-13 |

## 変更と検証

LU 採用は0件。マスターと生成物の判定は維持。AGENTS.md、README、getstarting.example、scripts/check_overview.py と scripts/test_collection.py に区分・専用台帳・検査を追加した。

- `python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json` で140件、互換27組が一致。
- `python scripts/sync_collection.py` で差分なし。
- `python -m unittest discover -s scripts` で13件成功。LU の受理、未定義区分の拒否、生成物とリンクを確認した。手元に台帳がある場合、購入予定・希望の各行について、分類、振り分け、番号の順序と重複を読み取り専用で検査する。
- マスター140件と分類別 JSON、型番別ページ、目次のレア度を照合し、不一致は0件。個別の照合記録は Git 管理外。

## 贋作注意の表示

任意フィールド `FakeCaution` を 7400 系と同じ意味で受け付ける。検査と型番別ページの生成で真偽値と未判定を区別した。4000 系で具体的な判定根拠のない番号は未判定のままとした。

## 残課題

4057 は取寄せの実否や少量購入の可否が分かれば再判定する。在庫・発送・真贋の確認や発注は行っていない。
