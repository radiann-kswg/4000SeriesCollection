# 4000 系と 74HC 系の端子・電源比較（27 組）

参照日 2026-12-12。対応番号のある組について、下記の実型番と外形の端子図・動作条件を比較した。ピン番号は上面図またはメーカーの機能図による。記載した端子の対応は、他の端子、しきい値、タイミング、負荷、外形の互換性まで保証しない。HCT 品には適用しない。

各項目はメーカー、実型番、外形、資料番号、版、PDF ページの順。画像は拡大して端子番号と表の列を目視した。読み取り信頼度は図表の判読に対するもので、置換の成功率ではない。4000 系資料の SHA-256 は[出典台帳](../datasheets/datasheet_sources.json)にある。

## 40x02 / 74x4002

両品とも正電源は14番、接地は7番。出力は1・13番、未接続は6・8番。推奨電源はCD4002BEが3～18 V、CD74HC4002Eが2～6 V。

- TI(TexasInstruments) CD4002BE（PDIP-14）[SCHS015C](https://www.ti.com/lit/gpn/cd4002b) 2003-08、PDF 1・2 頁
- TI CD74HC4002E（PDIP-14）[SCHS197F](https://www.ti.com/lit/gpn/cd74hc4002) 2022-02、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x15 / 74x4015

両品とも正電源は16番、接地は8番。A系とB系のクロックは9・1番で、HCの1CP・2CPに対応する。推奨電源はCD4015BEが3～18 V、CD74HC4015Eが2～6 V。

- TI(TexasInstruments) CD4015BE（PDIP-16）[SCHS025D](https://www.ti.com/lit/gpn/cd4015b) 2003-10、PDF 1・2 頁
- TI CD74HC4015E（PDIP-16）[SCHS198C](https://www.ti.com/lit/gpn/cd74hc4015) 2003-05、PDF 1・3 頁
- 読み取り信頼度 90%

## 40x16 / 74x4016

両品とも正電源は14番、接地は7番。1–2番間のスイッチは13番で制御し、残る制御入力は5・6・12番。CD4016BEの推奨電源は3～18 V。CD74HC4016EはSCHS199Cの動作条件に2～10 V、絶対最大定格に上限7 Vとあり矛盾する。10 V動作を前提に置換せず、許容範囲をTIに確認する。

- TI(TexasInstruments) CD4016BE（PDIP-14）[SCHS026E](https://www.ti.com/lit/gpn/cd4016b) 2024-08、PDF 2・4 頁
- TI CD74HC4016E（PDIP-14）[SCHS199C](https://www.ti.com/lit/gpn/cd74hc4016) 2004-08、PDF 1・3 頁
- 読み取り信頼度 95%

## 40x17 / 74x4017

両品とも正電源は16番、接地は8番。クロック14番、リセット15番、桁上げ出力12番、0出力3番。推奨電源はCD4017BEが3～18 V、CD74HC4017Eが2～6 V。

- TI(TexasInstruments) CD4017BE（PDIP-16）[SCHS027C](https://www.ti.com/lit/gpn/cd4017b) 2004-02、PDF 1 頁
- TI CD74HC4017E（PDIP-16）[SCHS200D](https://www.ti.com/lit/gpn/cd74hc4017) 2003-10、PDF 1・3 頁
- 読み取り信頼度 90%

## 40x20 / 74x4020

両品とも正電源は16番、接地は8番。クロック10番、リセット11番。最下段出力は9番、最終段は3番。推奨電源はCD4020BEが3～18 V、SN74HC4020Nが2～6 V。

- TI(TexasInstruments) CD4020BE（PDIP-16）[SCHS030D](https://www.ti.com/lit/gpn/cd4020b) 2003-12、PDF 1・2 頁
- TI SN74HC4020N（PDIP-16）[SCLS158F](https://www.ti.com/lit/gpn/sn74hc4020) 2022-02、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x22 / 74x4022

両品とも正電源は16番、接地は8番。クロック14番、リセット15番、桁上げ出力12番。6・9番は未接続。推奨電源はCD4022BEが3～18 V、HD74HC4022Pが2～6 V。

- TI(TexasInstruments) CD4022BE（PDIP-16）[SCHS027C](https://www.ti.com/lit/gpn/cd4022b) 2004-02、PDF 1 頁
- Renesas HD74HC4022P（DILP-16）[REJ03D0646-0200](https://www.renesas.com/en/document/dst/hd74hc4022-datasheet?r=525066) Rev.2.00（2006-03-30）、PDF 4・3 頁
- 読み取り信頼度 90%

## 40x24 / 74x4024

両品とも正電源は14番、接地は7番。クロック1番、リセット2番、最終段出力3番。8・10・13番は未接続。推奨電源はCD4024BEが3～18 V、CD74HC4024Eが2～6 V。

- TI(TexasInstruments) CD4024BE（PDIP-14）[SCHS030D](https://www.ti.com/lit/gpn/cd4024b) 2003-12、PDF 1・2 頁
- TI CD74HC4024E（PDIP-14）[SCHS202D](https://www.ti.com/lit/gpn/cd74hc4024) 2022-03、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x28 / 74x4028

両品とも正電源は16番、接地は8番。BCD入力A・B・C・Dは10・13・12・11番、0出力は3番。推奨電源はCD4028BEが3～18 V、TC74HC4028Pが2～6 V。

- TI(TexasInstruments) CD4028BE（PDIP-16）[SCHS033C](https://www.ti.com/lit/gpn/cd4028b) 2003-10、PDF 1・2 頁
- 東芝 TC74HC4028P（DIP-16）[TC74HC4028P/F](https://bitsavers.trailing-edge.com/components/toshiba/_dataBook/1986_Toshiba_Logic_TC74HC_Series.pdf#page=573) 1986年版（予備資料）（東芝 Logic TC74HC Series 印刷 570 頁）、PDF 573 頁
- 読み取り信頼度 90%

## 40x40 / 74x4040

両品とも正電源は16番、接地は8番。クロック10番、リセット11番。最下段出力は9番、最終段は1番。推奨電源はCD4040BEが3～18 V、SN74HC4040Nが2～6 V。

- TI(TexasInstruments) CD4040BE（PDIP-16）[SCHS030D](https://www.ti.com/lit/gpn/cd4040b) 2003-12、PDF 1・2 頁
- TI SN74HC4040N（PDIP-16）[SCLS160E](https://www.ti.com/lit/gpn/sn74hc4040) 2022-03、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x46 / 74x4046

両品とも正電源は16番、接地は8番。1番は位相比較パルス出力。15番は4000側のツェナー端子からHC側の第3位相比較器出力に変わる。ツェナー用配線を流用しない。CD4046BEのVCOはPLL動作で5～18 V、固定発振で3～18 V。CD74HC4046AEはVCO部3～6 V、デジタル部2～6 V。

- TI(TexasInstruments) CD4046BE（PDIP-16）[SCHS043B](https://www.ti.com/lit/gpn/cd4046b) 2003-07、PDF 1・2 頁
- TI CD74HC4046AE（PDIP-16）[SCHS204J](https://www.ti.com/lit/gpn/cd74hc4046a) 2003-12、PDF 2・1 頁
- 読み取り信頼度 90%

## 40x49 / 74x4049

両品とも正電源は1番、接地は8番。反転段の入力3番・出力2番。13・16番は未接続で、16番に給電しない。推奨電源はCD4049UBEが3～18 V、CD74HC4049Eが2～6 V。

- TI(TexasInstruments) CD4049UBE（PDIP-16）[SCHS046L](https://www.ti.com/lit/gpn/cd4049ub) 2026-02、PDF 3・6 頁
- TI CD74HC4049E（PDIP-16）[SCHS205I](https://www.ti.com/lit/gpn/cd74hc4049) 2005-02、PDF 1・3 頁
- 読み取り信頼度 95%

## 40x50 / 74x4050

両品とも正電源は1番、接地は8番。非反転段の入力3番・出力2番。13・16番は未接続で、16番に給電しない。推奨電源はCD4050BEが3～18 V、CD74HC4050Eが2～6 V。

- TI(TexasInstruments) CD4050BE（PDIP-16）[SCHS046L](https://www.ti.com/lit/gpn/cd4050b) 2026-02、PDF 3・6 頁
- TI CD74HC4050E（PDIP-16）[SCHS205I](https://www.ti.com/lit/gpn/cd74hc4050) 2005-02、PDF 1・3 頁
- 読み取り信頼度 95%

## 40x51 / 74x4051

両品とも正電源は16番、接地は8番。負電源VEEは7番、禁止入力は6番。共通端子3番、選択入力は11・10・9番。CD4051BEの特長欄は単電源3～20 V。20 Vは絶対最大定格と同値で、設計上の余裕はない。CD74HC4051Eの推奨範囲はVCCが2～6 V、VEEが−6～0 V、VCC−VEEが2～10 Vで、すべてを満たす必要がある。

- TI(TexasInstruments) CD4051BE（PDIP-16）[SCHS047O](https://www.ti.com/lit/gpn/cd4051b) 2026-05、PDF 3・1・5 頁
- TI CD74HC4051E（PDIP-16）[SCHS122O](https://www.ti.com/lit/gpn/cd74hc4051) 2026-01、PDF 3・7 頁
- 読み取り信頼度 95%

## 40x52 / 74x4052

両品とも正電源は16番、接地は8番。負電源VEEは7番、禁止入力は6番。2組の共通端子は13・3番、選択入力は10・9番。CD4052BEの特長欄は単電源3～20 V。20 Vは絶対最大定格と同値で、設計上の余裕はない。CD74HC4052Eの推奨範囲はVCCが2～6 V、VEEが−6～0 V、VCC−VEEが2～10 Vで、すべてを満たす必要がある。

- TI(TexasInstruments) CD4052BE（PDIP-16）[SCHS047O](https://www.ti.com/lit/gpn/cd4052b) 2026-05、PDF 3・1・5 頁
- TI CD74HC4052E（PDIP-16）[SCHS122O](https://www.ti.com/lit/gpn/cd74hc4052) 2026-01、PDF 4・7 頁
- 読み取り信頼度 95%

## 40x53 / 74x4053

両品とも正電源は16番、接地は8番。負電源VEEは7番、禁止入力は6番。3組の共通端子は14・15・4番、選択入力は順に11・10・9番。CD4053BEの特長欄は単電源3～20 V。20 Vは絶対最大定格と同値で、設計上の余裕はない。CD74HC4053Eの推奨範囲はVCCが2～6 V、VEEが−6～0 V、VCC−VEEが2～10 Vで、すべてを満たす必要がある。

- TI(TexasInstruments) CD4053BE（PDIP-16）[SCHS047O](https://www.ti.com/lit/gpn/cd4053b) 2026-05、PDF 3・1・5 頁
- TI CD74HC4053E（PDIP-16）[SCHS122O](https://www.ti.com/lit/gpn/cd74hc4053) 2026-01、PDF 5・7 頁
- 読み取り信頼度 95%

## 40x59 / 74x4059

両品とも正電源は24番、接地は12番。クロック1番、ラッチ制御2番、分周出力23番。4000側はA品。推奨電源はCD4059AMが3～12 V、CD74HC4059M96が2～6 V。

- TI(TexasInstruments) CD4059AM（SOIC-24）[SCHS109B](https://www.ti.com/lit/gpn/cd4059a) 2003-06、PDF 1・2 頁
- TI CD74HC4059M96（SOIC-24）[SCHS206B](https://www.ti.com/lit/gpn/cd74hc4059) 2003-05、PDF 2・4 頁
- 読み取り信頼度 90%

## 40x60 / 74x4060

両品とも正電源は16番、接地は8番。リセット12番、クロック入力11番、発振回路の出力は9・10番。外付け発振定数は再確認する。推奨電源はCD4060BEが3～18 V、SN74HC4060Nが2～6 V。

- TI(TexasInstruments) CD4060BE（PDIP-16）[SCHS049C](https://www.ti.com/lit/gpn/cd4060b) 2003-10、PDF 1・2 頁
- TI SN74HC4060N（PDIP-16）[SCLS161D](https://www.ti.com/lit/gpn/sn74hc4060) 2003-09、PDF 1・3 頁
- 読み取り信頼度 90%

## 40x66 / 74x4066

両品とも正電源は14番、接地は7番。1–2番間の制御は13番。HCは2 V以下でオン抵抗の非線形性が大きく、TIはデジタル信号のみを推奨する。推奨電源はCD4066BEが3～18 V、SN74HC4066Nが1～6 V。

- TI(TexasInstruments) CD4066BE（PDIP-14）[SCHS051J](https://www.ti.com/lit/gpn/cd4066b) 2024-08、PDF 3・4 頁
- TI SN74HC4066N（PDIP-14）[SCLS325K](https://www.ti.com/lit/gpn/sn74hc4066) 2024-02、PDF 3・4 頁
- 読み取り信頼度 95%

## 40x67 / 74x4067

両品とも正電源は24番、接地は12番。共通端子1番、禁止入力15番。選択入力の下位から10・11・14・13番。推奨電源はCD4067BM96が3～18 V、CD74HC4067M96が2～6 V。

- TI(TexasInstruments) CD4067BM96（SOIC-24）[SCHS052D](https://www.ti.com/lit/gpn/cd4067b) 2024-08、PDF 2・5 頁
- TI CD74HC4067M96（SOIC-24）[SCHS209D](https://www.ti.com/lit/gpn/cd74hc4067) 2024-12、PDF 4・6 頁
- 読み取り信頼度 95%

## 40x72 / 74x4072

両品とも正電源は14番、接地は7番。出力は1・13番。第1ゲートの入力は2～5番。推奨電源はCD4072BEが3～18 V、TC74HC4072APが2～6 V。

- TI(TexasInstruments) CD4072BE（PDIP-14）[SCHS056D](https://www.ti.com/lit/gpn/cd4072b) 2003-08、PDF 1 頁
- 東芝 TC74HC4072AP（DIP-14）[TC74HC4072AP/AF](https://xonstorage.z8.web.core.windows.net/pdf/2636352_TC74HC4072AFF_link.pdf) 2014-03-01、PDF 1 頁
- 読み取り信頼度 90%

## 40x75 / 74x4075

両品とも正電源は14番、接地は7番。出力は6・9・10番。1・2・8番の入力は9番出力に対応する。推奨電源はCD4075BEが3～18 V、CD74HC4075Eが2～6 V。

- TI(TexasInstruments) CD4075BE（PDIP-14）[SCHS056D](https://www.ti.com/lit/gpn/cd4075b) 2003-08、PDF 1 頁
- TI CD74HC4075E（PDIP-14）[SCHS210H](https://www.ti.com/lit/gpn/cd74hc4075) 2021-06、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x78 / 74x4078

両品とも正電源は14番、接地は7番。1番がOR出力、13番がNOR出力。6・8番は未接続。推奨電源はCD4078BEが3～18 V、MM74HC4078Nが2～6 V。

- TI(TexasInstruments) CD4078BE（PDIP-14）[SCHS059C](https://www.ti.com/lit/gpn/cd4078b) 2003-09、PDF 1 頁
- National Semiconductor MM74HC4078N（PDIP-14）[TL/F/5135](https://bitsavers.trailing-edge.com/components/national/_dataBooks/1984_National_Logic_Databook_Volume_1.pdf#page=702) 1984年版（National Logic Databook Vol. 1 印刷 3-405）、PDF 702 頁
- 読み取り信頼度 90%

## 40x94 / 74x4094

両品とも正電源は16番、接地は8番。ストローブ1番、データ2番、クロック3番、出力許可15番。直列出力は9・10番。推奨電源はCD4094BEが3～18 V、CD74HC4094Eが2～6 V。

- TI(TexasInstruments) CD4094BE（PDIP-16）[SCHS063B](https://www.ti.com/lit/gpn/cd4094b) 2003-07、PDF 1・2 頁
- TI CD74HC4094E（PDIP-16）[SCHS211F](https://www.ti.com/lit/gpn/cd74hc4094) 2022-03、PDF 3・4 頁
- 読み取り信頼度 90%

## 40x102 / 74x40102

両品とも正電源は16番、接地は8番。BCDカウンタ。クロック1番、非同期ロード9番、同期ロード15番、終端出力14番。推奨電源はCD40102BEが3～18 V、CD74HC40102Eが2～6 V。

- TI(TexasInstruments) CD40102BE（PDIP-16）[SCHS095B](https://www.ti.com/lit/gpn/cd40102b) 2003-07、PDF 1・4・7 頁
- RCA CD74HC40102E（PDIP-16）[File1596](https://ftpmirror.your.org/pub/misc/bitsavers/components/rca/_dataBooks/1986_RCA_High_Speed_CMOS.pdf#page=612) 1986年版（RCA High Speed CMOS 印刷 611・605 頁）、PDF 612・606 頁
- 読み取り信頼度 90%

## 40x103 / 74x40103

両品とも正電源は16番、接地は8番。2進カウンタ。クロック1番、非同期ロード9番、同期ロード15番、終端出力14番。推奨電源はCD40103BEが3～18 V、CD74HC40103Eが2～6 V。

- TI(TexasInstruments) CD40103BE（PDIP-16）[SCHS095B](https://www.ti.com/lit/gpn/cd40103b) 2003-07、PDF 1・5・7 頁
- TI CD74HC40103E（PDIP-16）[SCHS221D](https://www.ti.com/lit/gpn/cd74hc40103) 2003-10、PDF 2・3 頁
- 読み取り信頼度 90%

## 40x104 / 74x40104

両品とも正電源は16番、接地は8番。出力制御1番、右・左シフト用直列入力は2・7番、クロック11番。推奨電源はCD40104BEが3～18 V、CD74HC40104Eが2～6 V。

- RCA CD40104BE（PDIP-16）[RCA COS/MOS Integrated Circuits, File No. 1220](https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1980_RCA_COS_MOS_Integrated_Circuits.pdf#page=373) 1980-09（RCA 印刷 372・373 頁）、PDF 373・374 頁
- RCA CD74HC40104E（PDIP-16）[File1661](https://ftpmirror.your.org/pub/misc/bitsavers/components/rca/_dataBooks/1986_RCA_High_Speed_CMOS.pdf#page=614) 1986年版（RCA High Speed CMOS 印刷 613・615 頁）、PDF 614・616 頁
- 読み取り信頼度 90%

## 40x105 / 74x40105

両品とも正電源は16番、接地は8番。1番は3ステート制御、15番はシフトアウト。4000側は15番がLのときに1番をHからLへ変えると先頭語を失う。HC側ではシフトアウトが独立し、この制約がない。推奨電源はCD40105BEが3～18 V、CD74HC40105Eが2～6 V。

- TI(TexasInstruments) CD40105BE（PDIP-16）[SCHS096](https://www.ti.com/lit/gpn/cd40105b) 改訂記号なし、PDF 1・2 頁
- TI CD74HC40105E（PDIP-16）[SCHS222C](https://www.ti.com/lit/gpn/cd74hc40105) 2003-10、PDF 1・2・5 頁
- 読み取り信頼度 90%

## 変更と検証

マスターの CompatibilityNotes を追加し、分類別 JSON と usage の型番別ページに同期。型番別ページから該当する照合記録にリンクした。53b6006 からのマスター差分は互換メモ 27 件のみ。同期差分なし、双方向 27 組一致、出典 140 件エラーなし、単体テスト 8 件成功。

```sh
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/check_datasheet_sources.py --cached
python -m unittest discover -s scripts -q
```

## 残課題

CD74HC4016E の電源上限はメーカー確認が必要。40x104 は今回の比較だけでは機能照合を完了しない。実回路への置換時は使用条件と実装する品番に合わせて電気特性とタイミングを照合する。
