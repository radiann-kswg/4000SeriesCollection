# 残り 88 型番の照合

## 目的

マスターのうち出典の PDF を登録済みで未照合だった 88 型番について、機能・回路数・ピン数を一次資料で確かめ、`Category`・`Description`・`Description_JP` を埋める。ゲート類 28 型番の照合（[記録](2026-12-12_gates_verification.md)）の続き。

## 変更点

- `overview/4000_series_ic_overview.json`: 88 型番の `Category`・`Description`・`Description_JP` を埋め、`Verified` を `true` にした。回路数の訂正 2 件（下記）。
- `scripts/sync_collection.py --apply` で分類別一覧・型番別ページ・索引を作り直した。
- `README.md`: 「いまの状態」の照合済みの件数を 28 から 116 に直した。

## 照合した資料と方法

`datasheets/datasheet_sources.json` に登録済みの 70 冊（SHA-256 一致を確認）。各冊の 1 ページ目の表題・機能の要約・端子図を画像で目視した（表題は大きな活字で、型番と機能名が 1 対 1 に並ぶ。読み取り信頼度 90% 以上）。複数の型番をまとめた資料（CD4051B/52B/53B など）は、本文の機能説明の行を文字層で確かめてから該当ページを目視した。ピン数は出典のパッケージ欄と一致した（食い違い 0 件）。

| 汎用型番 | 機能 | 回路数 / ピン数 | 分類 | 確認した実型番と資料 |
| --- | --- | --- | --- | --- |
| `40x07` | 相補対トランジスタ2組＋インバータ1回路 | 3 / 14 | `99_other` | TI `CD4007UBE`（PDIP-14）、[SCHS018C](https://www.ti.com/lit/gpn/cd4007ub)（2003-09 改訂） |
| `40x08` | 4ビット全加算器（桁上げ先見出力付き） | 1 / 16 | `10_arithmetic` | onsemi `MC14008BDR2G`（SOIC-16）、[MC14008B/D](https://www.onsemi.com/pdf/datasheet/mc14008b-d.pdf)（Rev. 9） |
| `40x13` | 2回路Dフリップフロップ（セット・リセット付き） | 2 / 14 | `05_flipflops_latches` | TI `CD4013BE`（PDIP-14）、[SCHS023E](https://www.ti.com/lit/gpn/cd4013b)（2016-09 改訂） |
| `40x14` | 8段スタティックシフトレジスタ（同期パラレル/シリアル入力、シリアル出力） | 1 / 16 | `09_registers` | TI `CD4014BE`（PDIP-16）、[SCHS024C](https://www.ti.com/lit/gpn/cd4014b)（2003-10 改訂） |
| `40x15` | 2回路4段スタティックシフトレジスタ（シリアル入力、パラレル出力） | 2 / 16 | `09_registers` | TI `CD4015BE`（PDIP-16）、[SCHS025D](https://www.ti.com/lit/gpn/cd4015b)（2003-10 改訂） |
| `40x16` | 4回路双方向アナログスイッチ | 4 / 14 | `16_analog_mixed_signal` | TI `CD4016BE`（PDIP-14）、[SCHS026E](https://www.ti.com/lit/gpn/cd4016b)（2024-08 改訂） |
| `40x17` | 10進ジョンソンカウンタ（10本のデコード出力） | 1 / 16 | `08_counters` | TI `CD4017BE`（PDIP-16）、[SCHS027C](https://www.ti.com/lit/gpn/cd4017b)（2004-02 改訂） |
| `40x18` | プリセット付きN分周カウンタ（5段ジョンソン） | 1 / 16 | `08_counters` | TI `CD4018BE`（PDIP-16）、[SCHS028C](https://www.ti.com/lit/gpn/cd4018b)（2003-10 改訂） |
| `40x20` | 14段2進リップルカウンタ | 1 / 16 | `08_counters` | TI `CD4020BE`（PDIP-16）、[SCHS030D](https://www.ti.com/lit/gpn/cd4020b)（2003-12 改訂） |
| `40x21` | 8段スタティックシフトレジスタ（非同期パラレル/シリアル入力、シリアル出力） | 1 / 16 | `09_registers` | TI `CD4021BE`（PDIP-16）、[SCHS024C](https://www.ti.com/lit/gpn/cd4021b)（2003-10 改訂） |
| `40x22` | 8進ジョンソンカウンタ（8本のデコード出力） | 1 / 16 | `08_counters` | TI `CD4022BE`（PDIP-16）、[SCHS027C](https://www.ti.com/lit/gpn/cd4022b)（2004-02 改訂） |
| `40x24` | 7段2進リップルカウンタ | 1 / 14 | `08_counters` | TI `CD4024BE`（PDIP-14）、[SCHS030D](https://www.ti.com/lit/gpn/cd4024b)（2003-12 改訂） |
| `40x26` | 10進カウンタ（7セグメントデコード出力、表示イネーブル付き） | 1 / 16 | `08_counters` | TI `CD4026BE`（PDIP-16）、[SCHS031B](https://www.ti.com/lit/gpn/cd4026b)（2003-07 改訂） |
| `40x27` | 2回路JKマスタスレーブフリップフロップ（セット・リセット付き） | 2 / 16 | `05_flipflops_latches` | TI `CD4027BE`（PDIP-16）、[SCHS032D](https://www.ti.com/lit/gpn/cd4027b)（2021-07 改訂） |
| `40x28` | BCD→10進デコーダ | 1 / 16 | `06_encoders_decoders` | TI `CD4028BE`（PDIP-16）、[SCHS033C](https://www.ti.com/lit/gpn/cd4028b)（2003-10 改訂） |
| `40x29` | プリセット付きアップ/ダウンカウンタ（2進/BCD切替） | 1 / 16 | `08_counters` | TI `CD4029BE`（PDIP-16）、[SCHS034C](https://www.ti.com/lit/gpn/cd4029b)（2003-10 改訂） |
| `40x31` | 64段スタティックシフトレジスタ | 1 / 16 | `09_registers` | TI `CD4031BE`（PDIP-16）、[SCHS036B](https://www.ti.com/lit/gpn/cd4031b)（2003-07 改訂） |
| `40x33` | 10進カウンタ（7セグメントデコード出力、ゼロ消去付き） | 1 / 16 | `08_counters` | TI `CD4033BE`（PDIP-16）、[SCHS031B](https://www.ti.com/lit/gpn/cd4033b)（2003-07 改訂） |
| `40x34` | 8段双方向バスレジスタ（パラレル/シリアル入出力） | 1 / 24 | `09_registers` | TI `CD4034BM`（SOIC-24）、[SCHS037B](https://www.ti.com/lit/gpn/cd4034b)（2003-06 改訂） |
| `40x35` | 4段パラレル入出力シフトレジスタ（JKシリアル入力、正相/逆相出力） | 1 / 16 | `09_registers` | TI `CD4035BE`（PDIP-16）、[SCHS038C](https://www.ti.com/lit/gpn/cd4035b)（2003-10 改訂） |
| `40x40` | 12段2進リップルカウンタ | 1 / 16 | `08_counters` | TI `CD4040BE`（PDIP-16）、[SCHS030D](https://www.ti.com/lit/gpn/cd4040b)（2003-12 改訂） |
| `40x42` | 4回路クロック付きDラッチ | 4 / 16 | `05_flipflops_latches` | TI `CD4042BE`（PDIP-16）、[SCHS040D](https://www.ti.com/lit/gpn/cd4042b)（2003-10 改訂） |
| `40x43` | 4回路NOR型RSラッチ（3状態出力） | 4 / 16 | `05_flipflops_latches` | TI `CD4043BE`（PDIP-16）、[SCHS041D](https://www.ti.com/lit/gpn/cd4043b)（2003-10 改訂） |
| `40x44` | 4回路NAND型RSラッチ（3状態出力） | 4 / 16 | `05_flipflops_latches` | TI `CD4044BE`（PDIP-16）、[SCHS041D](https://www.ti.com/lit/gpn/cd4044b)（2003-10 改訂） |
| `40x45` | 水晶発振回路付き21段カウンタ | 1 / 16 | `08_counters` | TI `CD4045BE`（PDIP-16）、[SCHS042C](https://www.ti.com/lit/gpn/cd4045b)（2003-07 改訂） |
| `40x46` | 低消費電力PLL（VCO内蔵） | 1 / 16 | `16_analog_mixed_signal` | TI `CD4046BE`（PDIP-16）、[SCHS043B](https://www.ti.com/lit/gpn/cd4046b)（2003-07 改訂） |
| `40x47` | 低消費電力単安定/無安定マルチバイブレータ | 1 / 14 | `16_analog_mixed_signal` | TI `CD4047BE`（PDIP-14）、[SCHS044C](https://www.ti.com/lit/gpn/cd4047b)（2003-09 改訂） |
| `40x51` | 8チャネルアナログマルチプレクサ/デマルチプレクサ | 1 / 16 | `07_data_selectors_mux_demux` | TI `CD4051BE`（PDIP-16）、[SCHS047O](https://www.ti.com/lit/gpn/cd4051b)（2026-05 改訂） |
| `40x52` | 差動4チャネルアナログマルチプレクサ/デマルチプレクサ | 2 / 16 | `07_data_selectors_mux_demux` | TI `CD4052BE`（PDIP-16）、[SCHS047O](https://www.ti.com/lit/gpn/cd4052b)（2026-05 改訂） |
| `40x53` | 3回路2チャネルアナログマルチプレクサ/デマルチプレクサ | 3 / 16 | `07_data_selectors_mux_demux` | TI `CD4053BE`（PDIP-16）、[SCHS047O](https://www.ti.com/lit/gpn/cd4053b)（2026-05 改訂） |
| `40x54` | 4セグメント液晶ドライバ（ストローブ付きラッチ） | 1 / 16 | `06_encoders_decoders` | TI `CD4054BE`（PDIP-16）、[SCHS048C](https://www.ti.com/lit/gpn/cd4054b)（2003-10 改訂） |
| `40x55` | BCD→7セグメントデコーダ/ドライバ（表示周波数出力付き） | 1 / 16 | `06_encoders_decoders` | TI `CD4055BE`（PDIP-16）、[SCHS048C](https://www.ti.com/lit/gpn/cd4055b)（2003-10 改訂） |
| `40x56` | BCD→7セグメントデコーダ/ドライバ（ストローブ付きラッチ） | 1 / 16 | `06_encoders_decoders` | TI `CD4056BE`（PDIP-16）、[SCHS048C](https://www.ti.com/lit/gpn/cd4056b)（2003-10 改訂） |
| `40x59` | プログラマブルN分周カウンタ | 1 / 24 | `08_counters` | TI `CD4059AM`（SOIC-24）、[SCHS109B](https://www.ti.com/lit/gpn/cd4059a)（2003-06 改訂） |
| `40x60` | 発振回路付き14段2進リップルカウンタ | 1 / 16 | `08_counters` | TI `CD4060BE`（PDIP-16）、[SCHS049C](https://www.ti.com/lit/gpn/cd4060b)（2003-10 改訂） |
| `40x63` | 4ビット大小比較器 | 1 / 16 | `10_arithmetic` | TI `CD4063BE`（PDIP-16）、[SCHS050C](https://www.ti.com/lit/gpn/cd4063b)（2003-10 改訂） |
| `40x66` | 4回路双方向アナログスイッチ | 4 / 14 | `16_analog_mixed_signal` | TI `CD4066BE`（PDIP-14）、[SCHS051J](https://www.ti.com/lit/gpn/cd4066b)（2024-08 改訂） |
| `40x67` | 16チャネルアナログマルチプレクサ/デマルチプレクサ | 1 / 24 | `07_data_selectors_mux_demux` | TI `CD4067BM96`（SOIC-24）、[SCHS052D](https://www.ti.com/lit/gpn/cd4067b)（2024-08 改訂） |
| `40x76` | 4ビットDレジスタ（3状態出力） | 1 / 16 | `09_registers` | TI `CD4076BE`（PDIP-16）、[SCHS058C](https://www.ti.com/lit/gpn/cd4076b)（2003-10 改訂） |
| `40x89` | 2進レートマルチプライヤ | 1 / 16 | `14_system_controllers_timing` | TI `CD4089BE`（PDIP-16）、[SCHS062B](https://www.ti.com/lit/gpn/cd4089b)（2003-07 改訂） |
| `40x94` | 8段シフト＆ストアバスレジスタ（3状態出力） | 1 / 16 | `09_registers` | TI `CD4094BE`（PDIP-16）、[SCHS063B](https://www.ti.com/lit/gpn/cd4094b)（2003-07 改訂） |
| `40x97` | 差動8チャネルアナログマルチプレクサ/デマルチプレクサ | 1 / 24 | `07_data_selectors_mux_demux` | TI `CD4097BM`（SOIC-24）、[SCHS052D](https://www.ti.com/lit/gpn/cd4097b)（2024-08 改訂） |
| `40x98` | 2回路再トリガ可能単安定マルチバイブレータ（リセット付き） | 2 / 16 | `16_analog_mixed_signal` | TI `CD4098BE`（PDIP-16）、[SCHS065C](https://www.ti.com/lit/gpn/cd4098b)（2004-11 改訂） |
| `40x99` | 8ビットアドレス指定ラッチ | 1 / 16 | `05_flipflops_latches` | TI `CD4099BE`（PDIP-16）、[SCHS066C](https://www.ti.com/lit/gpn/cd4099b)（2003-10 改訂） |
| `45x02` | ストローブ付き6回路インバータ/バッファ（3状態出力） | 6 / 16 | `01_buffers_inverters` | TI `CD4502BE`（PDIP-16）、[SCHS067B](https://www.ti.com/lit/gpn/cd4502b)（2003-07 改訂） |
| `45x03` | 6回路非反転バッファ（3状態出力） | 6 / 16 | `01_buffers_inverters` | TI `CD4503BE`（PDIP-16）、[SCHS068C](https://www.ti.com/lit/gpn/cd4503b)（2003-10 改訂） |
| `45x04` | 6回路電圧レベル変換（TTL→CMOS、CMOS→CMOS） | 6 / 16 | `01_buffers_inverters` | TI `CD4504BE`（PDIP-16）、[SCHS069D](https://www.ti.com/lit/gpn/cd4504b)（2004-11 改訂） |
| `45x08` | 2回路4ビットラッチ（3状態出力） | 2 / 24 | `05_flipflops_latches` | TI `CD4508BM96`（SOIC-24）、[SCHS070B](https://www.ti.com/lit/gpn/cd4508b)（2003-06 改訂） |
| `45x10` | プリセット付きBCDアップ/ダウンカウンタ | 1 / 16 | `08_counters` | TI `CD4510BE`（PDIP-16）、[SCHS071B](https://www.ti.com/lit/gpn/cd4510b)（2003-07 改訂） |
| `45x11` | BCD→7セグメントラッチ/デコーダ/ドライバ | 1 / 16 | `06_encoders_decoders` | TI `CD4511BE`（PDIP-16）、[SCHS072B](https://www.ti.com/lit/gpn/cd4511b)（2003-07 改訂） |
| `45x12` | 8チャネルデータセレクタ（3状態出力） | 1 / 16 | `07_data_selectors_mux_demux` | TI `CD4512BE`（PDIP-16）、[SCHS073C](https://www.ti.com/lit/gpn/cd4512b)（2003-10 改訂） |
| `45x14` | 4ビットラッチ付き4→16デコーダ（選択出力がH） | 1 / 24 | `06_encoders_decoders` | TI `CD4514BM96`（SOIC-24）、[SCHS074A](https://www.ti.com/lit/gpn/cd4514b)（2003-06 改訂） |
| `45x15` | 4ビットラッチ付き4→16デコーダ（選択出力がL） | 1 / 24 | `06_encoders_decoders` | TI `CD4515BM96`（SOIC-24）、[SCHS074A](https://www.ti.com/lit/gpn/cd4515b)（2003-06 改訂） |
| `45x16` | プリセット付き2進アップ/ダウンカウンタ | 1 / 16 | `08_counters` | TI `CD4516BE`（PDIP-16）、[SCHS071B](https://www.ti.com/lit/gpn/cd4516b)（2003-07 改訂） |
| `45x17` | 2回路64段スタティックシフトレジスタ | 2 / 16 | `09_registers` | TI `CD4517BE`（PDIP-16）、[SCHS075](https://www.ti.com/lit/gpn/cd4517b)（改訂記号なし） |
| `45x18` | 2回路BCDアップカウンタ | 2 / 16 | `08_counters` | TI `CD4518BE`（PDIP-16）、[SCHS076D](https://www.ti.com/lit/gpn/cd4518b)（2004-03 改訂） |
| `45x20` | 2回路2進アップカウンタ | 2 / 16 | `08_counters` | TI `CD4520BE`（PDIP-16）、[SCHS076D](https://www.ti.com/lit/gpn/cd4520b)（2004-03 改訂） |
| `45x21` | 発振回路付き24段分周器 | 1 / 16 | `08_counters` | TI `CD4521BE`（PDIP-16）、[SCHS078C](https://www.ti.com/lit/gpn/cd4521b)（2003-10 改訂） |
| `45x22` | プログラマブルBCD N分周カウンタ | 1 / 16 | `08_counters` | TI `CD4522BE`（PDIP-16）、[SCHS079C](https://www.ti.com/lit/gpn/cd4522b)（2003-10 改訂） |
| `45x27` | BCDレートマルチプライヤ | 1 / 16 | `14_system_controllers_timing` | TI `CD4527BE`（PDIP-16）、[SCHS080C](https://www.ti.com/lit/gpn/cd4527b)（2003-07 改訂） |
| `45x32` | 8ビットプライオリティエンコーダ | 1 / 16 | `06_encoders_decoders` | TI `CD4532BE`（PDIP-16）、[SCHS082C](https://www.ti.com/lit/gpn/cd4532b)（2003-10 改訂） |
| `45x36` | プログラマブルタイマ（24段2進リップル） | 1 / 16 | `14_system_controllers_timing` | TI `CD4536BE`（PDIP-16）、[SCHS083B](https://www.ti.com/lit/gpn/cd4536b)（2003-03 改訂） |
| `45x38` | 2回路高精度単安定マルチバイブレータ（再トリガ・リセット可） | 2 / 16 | `16_analog_mixed_signal` | TI `CD14538BE`（PDIP-16）、[SCHS093C](https://www.ti.com/lit/gpn/cd14538b)（2003-10 改訂） |
| `45x41` | プログラマブルタイマ（RC発振回路内蔵） | 1 / 14 | `14_system_controllers_timing` | TI `CD4541BE`（PDIP-14）、[SCHS085E](https://www.ti.com/lit/gpn/cd4541b)（2003-09 改訂） |
| `45x43` | 液晶用BCD→7セグメントラッチ/デコーダ/ドライバ | 1 / 16 | `06_encoders_decoders` | TI `CD4543BE`（PDIP-16）、[SCHS086D](https://www.ti.com/lit/gpn/cd4543b)（2004-04 改訂） |
| `45x55` | 2回路2→4デコーダ/デマルチプレクサ（選択出力がH） | 2 / 16 | `06_encoders_decoders` | TI `CD4555BE`（PDIP-16）、[SCHS087D](https://www.ti.com/lit/gpn/cd4555b)（2003-10 改訂） |
| `45x56` | 2回路2→4デコーダ/デマルチプレクサ（選択出力がL） | 2 / 16 | `06_encoders_decoders` | TI `CD4556BE`（PDIP-16）、[SCHS087D](https://www.ti.com/lit/gpn/cd4556b)（2003-10 改訂） |
| `45x72` | 6回路ゲート（インバータ4・2入力NOR1・2入力NAND1） | 6 / 16 | `01_buffers_inverters` | onsemi `MC14572UBDG`（SOIC-16）、[MC14572UB/D](https://www.onsemi.com/pdf/datasheet/mc14572ub-d.pdf)（Rev. 11） |
| `45x84` | 6回路シュミットトリガインバータ | 6 / 14 | `01_buffers_inverters` | onsemi `MC14584BDG`（SOIC-14）、[MC14584B/D](https://www.onsemi.com/pdf/datasheet/mc14584b-d.pdf)（Rev. 10） |
| `45x85` | 4ビット大小比較器 | 1 / 16 | `10_arithmetic` | TI `CD4585BE`（PDIP-16）、[SCHS091B](https://www.ti.com/lit/gpn/cd4585b)（2003-07 改訂） |
| `47x24` | 8ビットアドレス指定ラッチ | 1 / 16 | `05_flipflops_latches` | TI `CD4724BE`（PDIP-16）、[SCHS092C](https://www.ti.com/lit/gpn/cd4724b)（2003-07 改訂） |
| `40x102` | 8段プリセット付き同期ダウンカウンタ（2桁BCD） | 1 / 16 | `08_counters` | TI `CD40102BE`（PDIP-16）、[SCHS095B](https://www.ti.com/lit/gpn/cd40102b)（2003-07 改訂） |
| `40x103` | 8段プリセット付き同期ダウンカウンタ（8ビット2進） | 1 / 16 | `08_counters` | TI `CD40103BE`（PDIP-16）、[SCHS095B](https://www.ti.com/lit/gpn/cd40103b)（2003-07 改訂） |
| `40x105` | 4ビット×16ワードFIFOレジスタ | 1 / 16 | `12_memory_storage` | TI `CD40105BE`（PDIP-16）、[SCHS096](https://www.ti.com/lit/gpn/cd40105b)（改訂記号なし） |
| `40x106` | 6回路シュミットトリガインバータ | 6 / 14 | `01_buffers_inverters` | TI `CD40106BE`（PDIP-14）、[SCHS097F](https://www.ti.com/lit/gpn/cd40106b)（2017-03 改訂） |
| `40x107` | 2回路2入力NANDバッファ/ドライバ（オープンドレイン出力） | 2 / 8 | `02_nand_and_gates` | TI `CD40107BE`（PDIP-8）、[SCHS098D](https://www.ti.com/lit/gpn/cd40107b)（2003-10 改訂） |
| `40x109` | 4回路低→高電圧レベル変換（3状態出力） | 4 / 16 | `01_buffers_inverters` | TI `CD40109BE`（PDIP-16）、[SCHS099B](https://www.ti.com/lit/gpn/cd40109b)（2003-01 改訂） |
| `40x110` | 10進アップ/ダウンカウンタ（ラッチ・7セグメント表示ドライバ付き） | 1 / 16 | `08_counters` | TI `CD40110BE`（PDIP-16）、[SCHS100](https://www.ti.com/lit/gpn/cd40110b)（改訂記号なし） |
| `40x117` | プログラマブル2回路4ビットバスターミネータ | 2 / 14 | `15_interfaces_links` | TI `CD40117BE`（PDIP-14）、[SCHS101C](https://www.ti.com/lit/gpn/cd40117b)（2003-09 改訂） |
| `40x147` | 10→4ライン BCDプライオリティエンコーダ | 1 / 16 | `06_encoders_decoders` | TI `CD40147BE`（PDIP-16）、[SCHS102C](https://www.ti.com/lit/gpn/cd40147b)（2003-10 改訂） |
| `40x160` | 同期プログラマブル4ビット10進カウンタ（非同期クリア） | 1 / 16 | `08_counters` | TI `CD40160BF3A`（CDIP-16）、[SCHS103C](https://www.ti.com/lit/gpn/cd40160b)（2003-07 改訂） |
| `40x161` | 同期プログラマブル4ビット2進カウンタ（非同期クリア） | 1 / 16 | `08_counters` | TI `CD40161BPWR`（TSSOP-16）、[SCHS103C](https://www.ti.com/lit/gpn/cd40161b)（2003-07 改訂） |
| `40x174` | 6回路Dフリップフロップ | 6 / 16 | `05_flipflops_latches` | TI `CD40174BE`（PDIP-16）、[SCHS104C](https://www.ti.com/lit/gpn/cd40174b)（2003-10 改訂） |
| `40x175` | 4回路Dフリップフロップ | 4 / 16 | `05_flipflops_latches` | TI `CD40175BE`（PDIP-16）、[SCHS105C](https://www.ti.com/lit/gpn/cd40175b)（2003-10 改訂） |
| `40x192` | プリセット付きBCDアップ/ダウンカウンタ（デュアルクロック、リセット付き） | 1 / 16 | `08_counters` | TI `CD40192BE`（PDIP-16）、[SCHS106B](https://www.ti.com/lit/gpn/cd40192b)（2003-07 改訂） |
| `40x193` | プリセット付き2進アップ/ダウンカウンタ（デュアルクロック、リセット付き） | 1 / 16 | `08_counters` | TI `CD40193BE`（PDIP-16）、[SCHS106B](https://www.ti.com/lit/gpn/cd40193b)（2003-07 改訂） |
| `40x194` | 4ビット双方向ユニバーサルシフトレジスタ | 1 / 16 | `09_registers` | TI `CD40194BE`（PDIP-16）、[SCHS107B](https://www.ti.com/lit/gpn/cd40194b)（2003-07 改訂） |
| `40x257` | 4回路2→1データセレクタ/マルチプレクサ（3状態出力） | 4 / 16 | `07_data_selectors_mux_demux` | TI `CD40257BE`（PDIP-16）、[SCHS108C](https://www.ti.com/lit/gpn/cd40257b)（2003-10 改訂） |

## 回路数の訂正

- `40x07`: Wikipedia の値 2 から 3 に直した。表題は相補対トランジスタ 2 組とインバータ 1 回路で、独立して使える区画を 3 と数えた。
- `40x76`: Wikipedia の値 4 から 1 に直した。4 ビットの D レジスタ 1 個（クロック・イネーブル・クリアを 4 ビットで共有）。

## 分類の決め方

- 7400SeriesCollection に対応品がある型番は、その分類に合わせた（シフトレジスタは `09_registers`、カウンタは `08_counters`、アナログマルチプレクサは `07_data_selectors_mux_demux`、アナログスイッチと PLL は `16_analog_mixed_signal`、FIFO は `12_memory_storage`）。
- 対応品の無い型番は 7400 側の似た型番に合わせた: 単安定マルチバイブレータ（`40x47`・`40x98`・`45x38`）は 74x123 と同じ `16_analog_mixed_signal`、レートマルチプライヤ（`40x89`・`45x27`）は 74x97 と同じ `14_system_controllers_timing`、7 セグメントのデコーダ/ドライバは 74x47 と同じ `06_encoders_decoders`。
- 7400 側と分けたもの: 同期カウンタ（`40x160`・`40x161`・`40x192`・`40x193`）は 7400 側の 74x160 などが `14_system_controllers_timing` だが、4000 側ではカウンタをすべて `08_counters` にまとめた。大小比較器（`40x63`・`45x85`）は 7400 側の 74x85 が `16_analog_mixed_signal` だが、`10_arithmetic` にした。
- 7 セグメント出力付きのカウンタ（`40x26`・`40x33`・`40x110`）は `08_counters`、プログラマブルタイマ（`45x36`・`45x41`）は `14_system_controllers_timing`、バスターミネータ `40x117` は `15_interfaces_links`、相補対 `40x07` は `99_other`。

## 検証結果

- `python3 scripts/sync_collection.py`: 差分なし（`--apply` の後）。
- `python3 scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json`: 140 件（照合済み 116 件、レア度あり 140 件）、7400 側との対応 27 組が一致。
- `python3 -m unittest discover -s scripts`: 8 件 OK。

## 残課題

- 出典の無い 24 型番は未照合のまま: `40x00`・`40x06`・`40x32`・`40x37`・`40x38`・`40x57`・`40x61`・`40x62`・`40x95`・`40x96`・`45x00`・`45x31`・`45x53`・`45x54`・`45x80`・`40x100`・`40x101`・`40x104`・`40x108`・`40x162`・`40x163`・`40x181`・`40x182`・`40x208`。TI に個別資料が無い型番が多い。onsemi・NXP・RCA のデータブックなどの一次資料を探す。
- 機能説明は表題からの要約。ピン配置・機能表・定格は照合していない。使用例を書くときに実型番ごとに確かめる。
