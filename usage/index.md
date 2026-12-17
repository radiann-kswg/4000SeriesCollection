# 型番別の配線チェック

型番から実型番ごとの端子、動作例、電気特性や時間条件を開く。項目名のリンクは資料の該当ページを指す。
PDF が先頭で開く場合は表示した PDF 頁に移動する。データブックには印刷頁も併記した。
「動作例」から配線前の照合記録と実機での確認状況を参照できる。

## 端子図の読み方

型番を開き「ピン配置と配線」の図を選ぶと拡大できる。切欠きを上にした上面図で、左上が 1 番。配線例の英字は端子を探す目印。同じ英字の端子同士をつなぐ意味はない。図の下で文字版を開ける。

[4051](parts/4051/4051.md) ではチャネル番号と物理端子番号を区別する。[4008](parts/4008/4008.md) のように動作例と端子図で外形が違う場合は、端子図の実型番と資料を先に確かめる。[4062](parts/4062/4062.md) は DIP・QUIP の図を掲載していない。

レア度の根拠は[ゲート28件](../work-in-progress/2026-12-12_gates_rarity.md)と[残り112件](../work-in-progress/2026-12-12_rarity.md) · [供給状況による再評価](../work-in-progress/2026-12-16_rarity-lifecycle.md)を参照。

[図の読み方](../docs/design/usage.md) · [4511 で表示を保持する](parts/4511/verification.md)

[![4511 は入力を 8 に変えても 1 を保持し、保持を解除すると 8 に変わる](parts/4511/operation.png)](parts/4511/verification.md)

## [01_buffers_inverters](../overview/categories/01_buffers_inverters.json)（13件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4009](parts/4009/4009.md) · [動作例](parts/4009/verification.md) | 6回路反転バッファ/レベル変換（アンバッファ） | Normal | 1 |
| [4010](parts/4010/4010.md) · [動作例](parts/4010/verification.md) | 6回路非反転バッファ/レベル変換 | Normal | 1 |
| [4041](parts/4041/4041.md) · [動作例](parts/4041/verification.md) | 4回路正相/逆相出力バッファ（アンバッファ） | Normal | 1 |
| [4049](parts/4049/4049.md) · [動作例](parts/4049/verification.md) | 6回路反転バッファ/レベル変換（アンバッファ） | Commons | 1 |
| [4050](parts/4050/4050.md) · [動作例](parts/4050/verification.md) | 6回路非反転バッファ/レベル変換 | Commons | 1 |
| [4069](parts/4069/4069.md) · [動作例](parts/4069/verification.md) | 6回路インバータ（アンバッファ） | Commons | 1 |
| [4502](parts/4502/4502.md) · [動作例](parts/4502/verification.md) | ストローブ付き6回路インバータ/バッファ（3状態出力） | Normal | 1 |
| [4503](parts/4503/4503.md) · [動作例](parts/4503/verification.md) | 6回路非反転バッファ（3状態出力） | Normal | 1 |
| [4504](parts/4504/4504.md) · [動作例](parts/4504/verification.md) | 6回路電圧レベル変換（TTL→CMOS、CMOS→CMOS） | Normal | 1 |
| [4572](parts/4572/4572.md) · [動作例](parts/4572/verification.md) | 6回路ゲート（インバータ4・2入力NOR1・2入力NAND1） | Normal+ | 1 |
| [4584](parts/4584/4584.md) · [動作例](parts/4584/verification.md) | 6回路シュミットトリガインバータ | Normal+ | 1 |
| [40106](parts/40106/40106.md) · [動作例](parts/40106/verification.md) | 6回路シュミットトリガインバータ | Commons | 1 |
| [40109](parts/40109/40109.md) · [動作例](parts/40109/verification.md) | 4回路低→高電圧レベル変換（3状態出力） | Normal | 1 |

## [02_nand_and_gates](../overview/categories/02_nand_and_gates.json)（11件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4011](parts/4011/4011.md) · [動作例](parts/4011/verification.md) | 4回路2入力NANDゲート | Commons | 1 |
| [4012](parts/4012/4012.md) · [動作例](parts/4012/verification.md) | 2回路4入力NANDゲート | Normal | 1 |
| [4023](parts/4023/4023.md) · [動作例](parts/4023/verification.md) | 3回路3入力NANDゲート | Normal | 1 |
| [4068](parts/4068/4068.md) · [動作例](parts/4068/verification.md) | 8入力NAND/ANDゲート | Normal | 1 |
| [4073](parts/4073/4073.md) · [動作例](parts/4073/verification.md) | 3回路3入力ANDゲート | Normal | 1 |
| [4081](parts/4081/4081.md) · [動作例](parts/4081/verification.md) | 4回路2入力ANDゲート | Commons | 1 |
| [4082](parts/4082/4082.md) · [動作例](parts/4082/verification.md) | 2回路4入力ANDゲート | Normal | 1 |
| [4085](parts/4085/4085.md) · [動作例](parts/4085/verification.md) | 2回路2ワイド2入力AND-OR-インバートゲート | Normal | 1 |
| [4086](parts/4086/4086.md) · [動作例](parts/4086/verification.md) | 拡張可能4ワイド2入力AND-OR-インバートゲート | Normal | 1 |
| [4093](parts/4093/4093.md) · [動作例](parts/4093/verification.md) | 4回路2入力NANDシュミットトリガ | Normal | 1 |
| [40107](parts/40107/40107.md) · [動作例](parts/40107/verification.md) | 2回路2入力NANDバッファ/ドライバ（オープンドレイン出力） | Normal | 1 |

## [03_nor_or_gates](../overview/categories/03_nor_or_gates.json)（8件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4000](parts/4000/4000.md) · [動作例](parts/4000/verification.md) | 2回路3入力NORゲート＋インバータ1回路 | Rare | 1 |
| [4001](parts/4001/4001.md) · [動作例](parts/4001/verification.md) | 4回路2入力NORゲート | Commons | 1 |
| [4002](parts/4002/4002.md) · [動作例](parts/4002/verification.md) | 2回路4入力NORゲート | Normal | 1 |
| [4025](parts/4025/4025.md) · [動作例](parts/4025/verification.md) | 3回路3入力NORゲート | Normal | 1 |
| [4071](parts/4071/4071.md) · [動作例](parts/4071/verification.md) | 4回路2入力ORゲート | Commons | 1 |
| [4072](parts/4072/4072.md) · [動作例](parts/4072/verification.md) | 2回路4入力ORゲート | Normal | 1 |
| [4075](parts/4075/4075.md) · [動作例](parts/4075/verification.md) | 3回路3入力ORゲート | Normal | 1 |
| [4078](parts/4078/4078.md) · [動作例](parts/4078/verification.md) | 8入力NOR/ORゲート | Normal | 1 |

## [04_xor_xnor_gates](../overview/categories/04_xor_xnor_gates.json)（3件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4030](parts/4030/4030.md) · [動作例](parts/4030/verification.md) | 4回路XORゲート | Normal | 1 |
| [4070](parts/4070/4070.md) · [動作例](parts/4070/verification.md) | 4回路XORゲート | Commons | 1 |
| [4077](parts/4077/4077.md) · [動作例](parts/4077/verification.md) | 4回路XNORゲート | Normal | 1 |

## [05_flipflops_latches](../overview/categories/05_flipflops_latches.json)（12件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4013](parts/4013/4013.md) · [動作例](parts/4013/verification.md) | 2回路Dフリップフロップ（セット・リセット付き） | Commons | 1 |
| [4027](parts/4027/4027.md) · [動作例](parts/4027/verification.md) | 2回路JKマスタスレーブフリップフロップ（セット・リセット付き） | Normal | 1 |
| [4042](parts/4042/4042.md) · [動作例](parts/4042/verification.md) | 4回路クロック付きDラッチ | Normal | 1 |
| [4043](parts/4043/4043.md) · [動作例](parts/4043/verification.md) | 4回路NOR型RSラッチ（3状態出力） | Normal | 1 |
| [4044](parts/4044/4044.md) · [動作例](parts/4044/verification.md) | 4回路NAND型RSラッチ（3状態出力） | Normal | 1 |
| [4095](parts/4095/4095.md) · [動作例](parts/4095/verification.md) | ゲート付きJKマスタスレーブフリップフロップ（セット・リセット付き、J・K非反転入力） | Rare | 1 |
| [4096](parts/4096/4096.md) · [動作例](parts/4096/verification.md) | ゲート付きJKマスタスレーブフリップフロップ（セット・リセット付き、J・K反転/非反転入力） | Rare | 1 |
| [4099](parts/4099/4099.md) · [動作例](parts/4099/verification.md) | 8ビットアドレス指定ラッチ | Normal | 1 |
| [4508](parts/4508/4508.md) · [動作例](parts/4508/verification.md) | 2回路4ビットラッチ（3状態出力） | Normal+ | 1 |
| [4724](parts/4724/4724.md) · [動作例](parts/4724/verification.md) | 8ビットアドレス指定ラッチ | Normal | 1 |
| [40174](parts/40174/40174.md) · [動作例](parts/40174/verification.md) | 6回路Dフリップフロップ | Normal | 1 |
| [40175](parts/40175/40175.md) · [動作例](parts/40175/verification.md) | 4回路Dフリップフロップ | Normal | 1 |

## [06_encoders_decoders](../overview/categories/06_encoders_decoders.json)（12件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4028](parts/4028/4028.md) · [動作例](parts/4028/verification.md) | BCD→10進デコーダ | Normal | 1 |
| [4054](parts/4054/4054.md) · [動作例](parts/4054/verification.md) | 4セグメント液晶ドライバ（ストローブ付きラッチ） | Normal | 1 |
| [4055](parts/4055/4055.md) · [動作例](parts/4055/verification.md) | BCD→7セグメントデコーダ/ドライバ（表示周波数出力付き） | Abolition(R+) | 1 |
| [4056](parts/4056/4056.md) · [動作例](parts/4056/verification.md) | BCD→7セグメントデコーダ/ドライバ（ストローブ付きラッチ） | Normal | 1 |
| [4511](parts/4511/4511.md) · [動作例](parts/4511/verification.md) | BCD→7セグメントラッチ/デコーダ/ドライバ | Commons | 1 |
| [4514](parts/4514/4514.md) · [動作例](parts/4514/verification.md) | 4ビットラッチ付き4→16デコーダ（選択出力がH） | Normal+ | 1 |
| [4515](parts/4515/4515.md) · [動作例](parts/4515/verification.md) | 4ビットラッチ付き4→16デコーダ（選択出力がL） | Normal+ | 1 |
| [4532](parts/4532/4532.md) · [動作例](parts/4532/verification.md) | 8ビットプライオリティエンコーダ | Normal | 1 |
| [4543](parts/4543/4543.md) · [動作例](parts/4543/verification.md) | 液晶用BCD→7セグメントラッチ/デコーダ/ドライバ | Normal | 1 |
| [4555](parts/4555/4555.md) · [動作例](parts/4555/verification.md) | 2回路2→4デコーダ/デマルチプレクサ（選択出力がH） | Normal+ | 1 |
| [4556](parts/4556/4556.md) · [動作例](parts/4556/verification.md) | 2回路2→4デコーダ/デマルチプレクサ（選択出力がL） | Normal | 1 |
| [40147](parts/40147/40147.md) · [動作例](parts/40147/verification.md) | 10→4ライン BCDプライオリティエンコーダ | Normal | 1 |

## [07_data_selectors_mux_demux](../overview/categories/07_data_selectors_mux_demux.json)（8件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4019](parts/4019/4019.md) · [動作例](parts/4019/verification.md) | 4回路AND/ORセレクトゲート | Normal | 1 |
| [4051](parts/4051/4051.md) · [動作例](parts/4051/verification.md) | 8チャネルアナログマルチプレクサ/デマルチプレクサ | Commons | 1 |
| [4052](parts/4052/4052.md) · [動作例](parts/4052/verification.md) | 差動4チャネルアナログマルチプレクサ/デマルチプレクサ | Commons | 1 |
| [4053](parts/4053/4053.md) · [動作例](parts/4053/verification.md) | 3回路2チャネルアナログマルチプレクサ/デマルチプレクサ | Commons | 1 |
| [4067](parts/4067/4067.md) · [動作例](parts/4067/verification.md) | 16チャネルアナログマルチプレクサ/デマルチプレクサ | Normal+ | 1 |
| [4097](parts/4097/4097.md) · [動作例](parts/4097/verification.md) | 差動8チャネルアナログマルチプレクサ/デマルチプレクサ | Normal+ | 1 |
| [4512](parts/4512/4512.md) · [動作例](parts/4512/verification.md) | 8チャネルデータセレクタ（3状態出力） | Normal | 1 |
| [40257](parts/40257/40257.md) · [動作例](parts/40257/verification.md) | 4回路2→1データセレクタ/マルチプレクサ（3状態出力） | Normal | 1 |

## [08_counters](../overview/categories/08_counters.json)（28件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4017](parts/4017/4017.md) · [動作例](parts/4017/verification.md) | 10進ジョンソンカウンタ（10本のデコード出力） | Commons | 1 |
| [4018](parts/4018/4018.md) · [動作例](parts/4018/verification.md) | プリセット付きN分周カウンタ（5段ジョンソン） | Normal | 1 |
| [4020](parts/4020/4020.md) · [動作例](parts/4020/verification.md) | 14段2進リップルカウンタ | Commons | 1 |
| [4022](parts/4022/4022.md) · [動作例](parts/4022/verification.md) | 8進ジョンソンカウンタ（8本のデコード出力） | Normal | 1 |
| [4024](parts/4024/4024.md) · [動作例](parts/4024/verification.md) | 7段2進リップルカウンタ | Normal | 1 |
| [4026](parts/4026/4026.md) · [動作例](parts/4026/verification.md) | 10進カウンタ（7セグメントデコード出力、表示イネーブル付き） | Normal | 1 |
| [4029](parts/4029/4029.md) · [動作例](parts/4029/verification.md) | プリセット付きアップ/ダウンカウンタ（2進/BCD切替） | Normal | 1 |
| [4033](parts/4033/4033.md) · [動作例](parts/4033/verification.md) | 10進カウンタ（7セグメントデコード出力、ゼロ消去付き） | Normal | 1 |
| [4040](parts/4040/4040.md) · [動作例](parts/4040/verification.md) | 12段2進リップルカウンタ | Normal | 1 |
| [4045](parts/4045/4045.md) · [動作例](parts/4045/verification.md) | 水晶発振回路付き21段カウンタ | Normal | 1 |
| [4059](parts/4059/4059.md) · [動作例](parts/4059/verification.md) | プログラマブルN分周カウンタ | Normal+ | 1 |
| [4060](parts/4060/4060.md) · [動作例](parts/4060/verification.md) | 発振回路付き14段2進リップルカウンタ | Commons | 1 |
| [4510](parts/4510/4510.md) · [動作例](parts/4510/verification.md) | プリセット付きBCDアップ/ダウンカウンタ | Normal | 1 |
| [4516](parts/4516/4516.md) · [動作例](parts/4516/verification.md) | プリセット付き2進アップ/ダウンカウンタ | Normal | 1 |
| [4518](parts/4518/4518.md) · [動作例](parts/4518/verification.md) | 2回路BCDアップカウンタ | Normal | 1 |
| [4520](parts/4520/4520.md) · [動作例](parts/4520/verification.md) | 2回路2進アップカウンタ | Normal | 1 |
| [4521](parts/4521/4521.md) · [動作例](parts/4521/verification.md) | 発振回路付き24段分周器 | Normal | 1 |
| [4522](parts/4522/4522.md) · [動作例](parts/4522/verification.md) | プログラマブルBCD N分周カウンタ | Normal | 1 |
| [4553](parts/4553/4553.md) · [動作例](parts/4553/verification.md) | 3桁BCDカウンタ（出力ラッチ、時分割多重出力） | Abolition(R+) | 1 |
| [40102](parts/40102/40102.md) · [動作例](parts/40102/verification.md) | 8段プリセット付き同期ダウンカウンタ（2桁BCD） | Normal | 1 |
| [40103](parts/40103/40103.md) · [動作例](parts/40103/verification.md) | 8段プリセット付き同期ダウンカウンタ（8ビット2進） | Normal | 1 |
| [40110](parts/40110/40110.md) · [動作例](parts/40110/verification.md) | 10進アップ/ダウンカウンタ（ラッチ・7セグメント表示ドライバ付き） | Normal | 1 |
| [40160](parts/40160/40160.md) · [動作例](parts/40160/verification.md) | 同期プログラマブル4ビット10進カウンタ（非同期クリア） | Normal | 1 |
| [40161](parts/40161/40161.md) · [動作例](parts/40161/verification.md) | 同期プログラマブル4ビット2進カウンタ（非同期クリア） | Normal+ | 1 |
| [40162](parts/40162/40162.md) · [動作例](parts/40162/verification.md) | 同期プログラマブル4ビット10進カウンタ（同期クリア） | Rare | 1 |
| [40163](parts/40163/40163.md) · [動作例](parts/40163/verification.md) | 同期プログラマブル4ビット2進カウンタ（同期クリア） | Rare | 1 |
| [40192](parts/40192/40192.md) · [動作例](parts/40192/verification.md) | プリセット付きBCDアップ/ダウンカウンタ（デュアルクロック、リセット付き） | Normal | 1 |
| [40193](parts/40193/40193.md) · [動作例](parts/40193/verification.md) | プリセット付き2進アップ/ダウンカウンタ（デュアルクロック、リセット付き） | Normal | 1 |

## [09_registers](../overview/categories/09_registers.json)（14件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4006](parts/4006/4006.md) · [動作例](parts/4006/verification.md) | 18段スタティックシフトレジスタ（4段・5段の4区画） | Abolition(R+) | 1 |
| [4014](parts/4014/4014.md) · [動作例](parts/4014/verification.md) | 8段スタティックシフトレジスタ（同期パラレル/シリアル入力、シリアル出力） | Normal | 1 |
| [4015](parts/4015/4015.md) · [動作例](parts/4015/verification.md) | 2回路4段スタティックシフトレジスタ（シリアル入力、パラレル出力） | Normal | 1 |
| [4021](parts/4021/4021.md) · [動作例](parts/4021/verification.md) | 8段スタティックシフトレジスタ（非同期パラレル/シリアル入力、シリアル出力） | Normal | 1 |
| [4031](parts/4031/4031.md) · [動作例](parts/4031/verification.md) | 64段スタティックシフトレジスタ | Normal | 1 |
| [4034](parts/4034/4034.md) · [動作例](parts/4034/verification.md) | 8段双方向バスレジスタ（パラレル/シリアル入出力） | Normal+ | 1 |
| [4035](parts/4035/4035.md) · [動作例](parts/4035/verification.md) | 4段パラレル入出力シフトレジスタ（JKシリアル入力、正相/逆相出力） | Normal | 1 |
| [4062](parts/4062/4062.md) · [動作例](parts/4062/verification.md) | 200段ダイナミックシフトレジスタ | ManiacRare(SSR) | 1 |
| [4076](parts/4076/4076.md) · [動作例](parts/4076/verification.md) | 4ビットDレジスタ（3状態出力） | Normal | 1 |
| [4094](parts/4094/4094.md) · [動作例](parts/4094/verification.md) | 8段シフト＆ストアバスレジスタ（3状態出力） | Commons | 1 |
| [4517](parts/4517/4517.md) · [動作例](parts/4517/verification.md) | 2回路64段スタティックシフトレジスタ | Normal | 1 |
| [40100](parts/40100/40100.md) · [動作例](parts/40100/verification.md) | 32段スタティック左右シフトレジスタ | ManiacRare(SSR) | 1 |
| [40104](parts/40104/40104.md) · [動作例](parts/40104/verification.md) | 4ビット双方向ユニバーサルシフトレジスタ（3状態出力） | Rare | 1 |
| [40194](parts/40194/40194.md) · [動作例](parts/40194/verification.md) | 4ビット双方向ユニバーサルシフトレジスタ | Normal | 1 |

## [10_arithmetic](../overview/categories/10_arithmetic.json)（8件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4008](parts/4008/4008.md) · [動作例](parts/4008/verification.md) | 4ビット全加算器（桁上げ先見出力付き） | Normal+ | 1 |
| [4032](parts/4032/4032.md) · [動作例](parts/4032/verification.md) | 3回路シリアル加算器（正論理） | Rare | 1 |
| [4038](parts/4038/4038.md) · [動作例](parts/4038/verification.md) | 3回路シリアル加算器（負論理） | Rare | 1 |
| [4057](parts/4057/4057.md) · [動作例](parts/4057/verification.md) | 4ビット算術論理演算ユニット（ALU、LSI） | ManiacRare(SSR) | 1 |
| [4063](parts/4063/4063.md) · [動作例](parts/4063/verification.md) | 4ビット大小比較器 | Normal | 1 |
| [4554](parts/4554/4554.md) · [動作例](parts/4554/verification.md) | 2ビット×2ビット並列2進乗算器 | Rare | 1 |
| [4585](parts/4585/4585.md) · [動作例](parts/4585/verification.md) | 4ビット大小比較器 | Normal | 1 |
| [40181](parts/40181/40181.md) · [動作例](parts/40181/verification.md) | 4ビット算術論理演算ユニット（ALU） | Rare | 1 |

## [11_error_detection_correction](../overview/categories/11_error_detection_correction.json)（2件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4531](parts/4531/4531.md) · [動作例](parts/4531/verification.md) | 12ビットパリティツリー | Rare | 1 |
| [40101](parts/40101/40101.md) · [動作例](parts/40101/verification.md) | 9ビットパリティジェネレータ/チェッカ | Rare | 1 |

## [12_memory_storage](../overview/categories/12_memory_storage.json)（5件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4061](parts/4061/4061.md) · [動作例](parts/4061/verification.md) | 256ワード×1ビットスタティックRAM | ManiacRare(SSR) | 1 |
| [4580](parts/4580/4580.md) · [動作例](parts/4580/verification.md) | 4×4マルチポートレジスタ（3状態出力） | Rare | 1 |
| [40105](parts/40105/40105.md) · [動作例](parts/40105/verification.md) | 4ビット×16ワードFIFOレジスタ | Normal | 1 |
| [40108](parts/40108/40108.md) · [動作例](parts/40108/verification.md) | 4×4マルチポートレジスタ（3状態出力、3-STATE A/B 制御入力） | Rare | 1 |
| [40208](parts/40208/40208.md) · [動作例](parts/40208/verification.md) | 4×4マルチポートレジスタ（3状態出力、ENABLE A/B 制御入力） | Rare | 1 |

## [14_system_controllers_timing](../overview/categories/14_system_controllers_timing.json)（4件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4089](parts/4089/4089.md) · [動作例](parts/4089/verification.md) | 2進レートマルチプライヤ | Normal | 1 |
| [4527](parts/4527/4527.md) · [動作例](parts/4527/verification.md) | BCDレートマルチプライヤ | Normal | 1 |
| [4536](parts/4536/4536.md) · [動作例](parts/4536/verification.md) | プログラマブルタイマ（24段2進リップル） | Normal | 1 |
| [4541](parts/4541/4541.md) · [動作例](parts/4541/verification.md) | プログラマブルタイマ（RC発振回路内蔵） | Normal | 1 |

## [15_interfaces_links](../overview/categories/15_interfaces_links.json)（1件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [40117](parts/40117/40117.md) · [動作例](parts/40117/verification.md) | プログラマブル2回路4ビットバスターミネータ | Normal | 1 |

## [16_analog_mixed_signal](../overview/categories/16_analog_mixed_signal.json)（6件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4016](parts/4016/4016.md) · [動作例](parts/4016/verification.md) | 4回路双方向アナログスイッチ | Normal | 1 |
| [4046](parts/4046/4046.md) · [動作例](parts/4046/verification.md) | 低消費電力PLL（VCO内蔵） | Commons | 1 |
| [4047](parts/4047/4047.md) · [動作例](parts/4047/verification.md) | 低消費電力単安定/無安定マルチバイブレータ | Commons | 1 |
| [4066](parts/4066/4066.md) · [動作例](parts/4066/verification.md) | 4回路双方向アナログスイッチ | Commons | 1 |
| [4098](parts/4098/4098.md) · [動作例](parts/4098/verification.md) | 2回路再トリガ可能単安定マルチバイブレータ（リセット付き） | Normal | 1 |
| [4538](parts/4538/4538.md) · [動作例](parts/4538/verification.md) | 2回路高精度単安定マルチバイブレータ（再トリガ・リセット可） | Normal | 1 |

## [18_carry_generators](../overview/categories/18_carry_generators.json)（1件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [40182](parts/40182/40182.md) · [動作例](parts/40182/verification.md) | 桁上げ先見ジェネレータ | Rare | 1 |

## [99_other](../overview/categories/99_other.json)（4件）

| 型番 | 機能または参考分類 | レア度 | 出典数 |
|---|---|---|---:|
| [4007](parts/4007/4007.md) · [動作例](parts/4007/verification.md) | 相補対トランジスタ2組＋インバータ1回路 | Normal | 1 |
| [4037](parts/4037/4037.md) · [動作例](parts/4037/verification.md) | 3回路AND/ORバイフェーズ対（スプリットフェーズ符号化・復号用） | Rare | 1 |
| [4048](parts/4048/4048.md) · [動作例](parts/4048/verification.md) | 機能切替式の拡張可能8入力ゲート（3状態出力） | Normal | 1 |
| [4500](parts/4500/4500.md) · [動作例](parts/4500/verification.md) | 工業用制御ユニット（1ビットプロセッサ） | Rare | 1 |
