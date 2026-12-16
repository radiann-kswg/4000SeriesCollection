# 4000系のDIP供給状況とレア度の再査定

2026-12-16 JST。140系列を再計数した。対象115系列のうち7件を変更、32件を根拠に基づいて維持、76件を保留した。Commons 21件、ManiacRare(SSR) 4件は固定。対応する74系の流通は含めない。

| 組 | 変更前 | 変更後 |
|---|---|---|
| Normal / Normal+ | 76 / 18 | 82 / 12 |
| Rare / Abolition(R+) | 19 / 2 | 18 / 3 |

## 変更した系列

TIの型番別注文表と正規流通の表示を照合した。資料番号末尾は改訂記号。参照日は全行2026-12-16。

| 番号 | 機能 | 変更前 → 変更後 | 完全型番・外形・資料 | 判定根拠 |
|---|---|---|---|---|
| 4033 | 10進カウンタ（7セグメントデコード出力、ゼロ消去付き） | Normal+ → Normal | [CD4033BE](https://www.ti.com/lit/ds/symlink/cd4033b.pdf#page=7)、PDIP-16 (N)、TI SCHS031B | NRND・Production。生産終了ではない |
| 4078 | 8入力NOR/ORゲート | Normal+ → Normal | [CD4078BE](https://www.ti.com/lit/ds/symlink/cd4078b.pdf#page=4)、PDIP-14 (N)、TI SCHS059C | PDIPはNRND・Production。CD4078BF（CDIP）はActive |
| 4522 | プログラマブルBCD N分周カウンタ | Normal+ → Normal | [CD4522BE](https://www.ti.com/lit/ds/symlink/cd4522b.pdf#page=8)、PDIP-16 (N)、TI SCHS079C | 注文型番はActive。本文の新規設計非推奨と区別 |
| 4553 | 3桁BCDカウンタ（出力ラッチ、時分割多重出力） | Rare → Abolition(R+) | [MC14553BCPG](https://tech.ebv.com/PCN/20029_1366986297.pdf#page=4)、PDIP-16、onsemi PD20029 | PD20029（2013-04-18）。Gなしも下記で確認 |
| 40117 | プログラマブル2回路4ビットバスターミネータ | Normal+ → Normal | [CD40117BE](https://www.ti.com/lit/ds/symlink/cd40117b.pdf#page=5)、PDIP-14 (N)、TI SCHS101C | 注文型番はActive。本文の新規設計非推奨と区別 |
| 40160 | 同期プログラマブル4ビット10進カウンタ（非同期クリア） | Normal+ → Normal | [CD40160BF3A](https://www.ti.com/lit/ds/symlink/cd40160b.pdf#page=8)、CDIP-16 (J)、TI SCHS103C | CDIPがActive。PDIPの現行性は未確認 |
| 40194 | 4ビット双方向ユニバーサルシフトレジスタ | Normal+ → Normal | [CD40194BE](https://www.ti.com/lit/ds/symlink/cd40194b.pdf#page=7)、PDIP-16 (N)、TI SCHS107B | 注文型番はActive。本文の新規設計非推奨と区別 |

4553は[MC14553BCPGの終了表示](https://www.digikey.com/en/products/detail/onsemi/MC14553BCPG/918958)と[MC14553BCPの終了表示](https://www.mouser.com/en/ProductDetail/onsemi/MC14553BCP?qs=g2rIOKKlpoa8uDf3PaLpKw%3D%3D)も確認した。PD20029の最終受注は2013-10-18、最終出荷は2014-04-18。onsemiの主要PDIPに限った根拠で、全メーカーの終了は未確認。

## 保留と例外

76件の内訳は、現行・終了等の混在57、未確認17、終了を個別品に限って確認したもの1、最終購入1。未確認のうち6件は索引・既存資料のみ。4006はPDIP終了と[CDIP継続](https://www.ti.com/product/CD4006B-MIL/part-details/CD4006BF3A)が混在する。[40161の注文表](https://www.ti.com/lit/ds/symlink/cd40161b.pdf#page=8)ではCD40161BEが最終購入、CD40161BF3Aが現行。4034もCDIPの最終購入期限を確認できず保留した。番号単位で異なる外形の終了には拡張していない。

## 変更と検証

マスター・分類別JSON・既存の型番ページのレア度を12ファイルで同期した（追加21行・削除21行）。全140件のJSON構文・一意性・順序・分類・表示、組外変更ゼロ、変更箇所以外のバイト一致を確認。購入予定の移管なし。Verified・真贋・所持・注文は変更なし。調査明細、例外、差分案はGit管理外に置いた。

`python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json` で140件と互換27組が一致。`git diff --check` も実施した。7400系の台帳ツールは使用していない。

## 残課題

保留品の追加メーカー照合と最終購入期限の追跡。個別包装のピッチ、在庫・購入可否、真贋・実機動作は未確定。外部カタログの更新は別工程。
