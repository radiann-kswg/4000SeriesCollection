# TC4030BP 展示タイル

[KiCad プロジェクト](tiles/4030/4030_tile.kicad_pro) · [回路図](tiles/4030/4030_tile.kicad_sch) · [基板](tiles/4030/4030_tile.kicad_pcb) · [BOM](tiles/4030/4030_bom.csv) · [試験手順](../../usage/parts/4030/01_xor_tile.md)

単体 50 mm 角、2 層、外部 5 V 専用。上面実装 33 点。U1 は 300 mil の DIP-20 ソケット、J1 は 2.54 mm の 2 ピンヘッダで、どちらも手はんだ。IC は抜き差し式で、ソケット・ヘッダとともに実装用 BOM から除く。

電源・端子・負荷は [東芝品の照合記録](../../usage/parts/4030/verification.md) による。入力は SPDT と直列 220 Ω、接点側に 15 kΩ プルダウン。通常入力の Dk は置かず Rk を接地する。出力は 15 kΩ と白 LED で H 点灯。抵抗は [UNI-ROYAL 0603WAF1502T5E](https://www.lcsc.com/product-detail/C22809.html) を選定。74 系用の 4.7 kΩ に置き換えない。

[未設計型番の一覧](remaining.md) に他の型番の検討条件を記載した。

## 再生成

**4030 専用。** `--generate` は一覧全体を 4030 の 1 件で書き直す。再生成や別型番の追加は [サンプル PCBA の設計手順](../SAMPLE_PCBA.md) に従う。

KiCad 10.0.3 と独立した姉妹リポジトリ [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection) （検査時の版 `cadbdbe`）を同じ親の下に置く。作図・検査時に限り共通の Python 関数とスイッチ概形を参照する。生成済みの KiCad ファイルはこのリポジトリだけで開ける。スイッチの STEP は概形で高さの保証には使えない。

```powershell
# 保存済みの版を検査する。KiCad 同梱 Python と kicad-cli を PATH に設定。
python ../7400SeriesCollection/scripts/check_specimen_tiles.py 4030
python scripts/specimen_4030.py
python ../7400SeriesCollection/scripts/audit_tile_assembly.py --via-gap --legend 4030
```

## 表示と発注前確認

[再検証記録](../../work-in-progress/2026-12-15_tile_silk.md) に部品の実装区分と解析結果を記載した。新版は文字高 1 mm 以上、文字線幅 0.15 mm 以上。[カスタムルール](tiles/4030/4030_tile.kicad_dru) をプロジェクトと同じ場所に置き、パッドからシルクまで 0.15 mm 以上を検査する。

## 発注保留

- [ ] 原図での最終照合、実寸・干渉・極性確認、試作での入力電圧と輝度
- [ ] 在庫・区分、製造データと CPL、実装回転、プレビューと見積もり
- [ ] 発注時は [チェックリスト](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/pcb-demo/ORDER_CHECKLIST.md) を複製し、A・C の入力プルダウンと抵抗値を本仕様に置き換える。クロックの検査は該当しない。F の動作確認は [4030 の試験手順](../../usage/parts/4030/01_xor_tile.md) を使う
