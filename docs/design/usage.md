# 4000 系の動作図を読む

[全型番の動作例と出典](../../usage/index.md)

## 同じ選択入力でも、信号が通るとは限らない

[4051 の照合記録](../../usage/parts/4051/verification.md)で中央と右の列を比べる。どちらも選択入力 CBA は 101。中央では共通端子がチャネル 5 につながり、右では INH を H にしたため、どのチャネルにもつながらない。

[![4051 の接続先がチャネル 0、チャネル 5、全経路開放の順に変わる](../../usage/parts/4051/operation.png)](../../usage/parts/4051/verification.md)

[4052](../../usage/parts/4052/verification.md) では X と Y が一緒に切り替わる。[4053](../../usage/parts/4053/verification.md) では a 系だけを切り替えたときに、b 系と c 系の点が動かないことを確認できる。

## 似た型番を並べて比べる

型番ごとの図は1型番の動作例を追う。下の3枚は、取り違えやすい型番を同じ向き・同じ段階で並べたもの。枠で囲んだ操作が、前の段から変えたもの。

### 表示を保持するか、消して数えるか

[![4511 は LE を H にすると入力を 8 に変えても表示は 1 のまま。4026 は消灯中のクロックも数え、再表示で 2 になる](images/usage_display_latch.png)](../../usage/parts/4511/verification.md)

[4511](../../usage/parts/4511/verification.md) は入力から表示を切り離す。[4026](../../usage/parts/4026/verification.md) は表示を消すだけで、計数は止めない。消灯と数字の 0 は、点灯するセグメントの数で見分ける。

### 選択線を変えると何本が替わるか

[![4051 は共通端子1本の接続先が 0、5、開放と変わる。4052 は X と Y が一緒に 0 から 2 へ。4053 は a 系だけが ax から ay に替わる](images/usage_switch_path.png)](../../usage/parts/4051/verification.md)

[4051](../../usage/parts/4051/verification.md)・[4052](../../usage/parts/4052/verification.md)・[4053](../../usage/parts/4053/verification.md)。経路は双方向なので矢印を付けていない。0〜7 や ax は接続先の名前で、ピン番号ではない。

### 並列入力をいつ取り込むか

[![4014 は選択を H にしただけでは取り込まず、クロックの立ち上がりで Q8 が H になる。4021 は立ち上がりを待たずに H になる。どちらも選択を L に戻した次の立ち上がりで Q8 は L](images/usage_shift_capture.png)](../../usage/parts/4014/verification.md)

[4014](../../usage/parts/4014/verification.md) は同期、[4021](../../usage/parts/4021/verification.md) は非同期。「—」はこの例で値を決めていない段で、初期化していない状態の値は描いていない。

74 系のバス駆動の比較図は [7400 系の図の読み方](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/design/usage.md)にある。

## 動作例と構造を読み比べる

動作例は端子に出る変化、[4000SeriesStructure](../../structures/README.md) の構造は信号の通り道を書く。同じ動作を二つの入口から読むと、選択入力の組がどの経路を閉じるのか、禁止入力がどこに効くのかを結び付けられる。

[![4051 の読み比べ。左は使用例（INH と CBA の組で共通端子が CH0、CH5、開放）と主な端子、中央は機能モデル（8 本から 1 本を選ぶ双方向スイッチ）、右は 4000SeriesStructure の parts/4051.md と双方向スイッチの構造。下に読む順と、禁止は選択と別の入口という注意](images/reading_compare_4051.png)](../../usage/parts/4051/4051.md)

左の使用例で CBA と INH の組の行き先を見て、右の構造（[parts/4051.md](../../structures/parts/4051.md)）で閉じる 1 本と禁止の経路をたどり、最後に資料で電源の範囲とオン抵抗の条件を読む。中央の機能モデルは論理の見取り図で、チップ内の配置や配線ではない。74 系の例（74x54）は [7400 系の図の読み方](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/design/usage.md)にある。

## 記号の読み方

| 表記 | 読み方 |
|---|---|
| 入力・操作 | 金色がデータ、水色が制御や操作。上から同じ列をたどると、そのときの条件が分かる。 |
| 観測・参考 | 濃い緑の行に期待結果を示す。「参考」は動作を追うための内部状態。端子で直接読めるとは限らない。 |
| H・L・Z | 上段が H、下段が L。中央の破線 Z は出力を解放した高インピーダンス状態。外部で測る電圧は接続先による。 |
| ↑・↓ | 立ち上がり・立ち下がり。回数が付いたときはその回数だけ繰り返す。 |
| ビット列・点列 | ビットは行名に示した順に読む。点列は左端が 0 番で、金色の点が選ばれた位置。端子の物理配置は示していない。 |
| — | この例で記載を省いた値。入力を浮かせてよいという意味はない。 |

**列の幅は時間を表さない。** 横に並ぶのは操作の段階、または比較する条件。境界で複数の線が変化していても、同時に切り替える指示にはならない。初期化、固定入力、信号の順序は本文を読み、実際の配線や待ち時間は右上の実型番に対応する資料で確認する。

## ほかの例

- [4511](../../usage/parts/4511/verification.md) の「保持開始」と「入力変更」を比べる。入力を 1 から 8 に変えても、保持中は 1 のまま。
- [4026](../../usage/parts/4026/verification.md) では消灯中のクロックが再表示後の数字にどう効くかを見る。
- [4017](../../usage/parts/4017/verification.md) は点の位置で一巡を追う。[40103](../../usage/parts/40103/verification.md) は内部の値と外から読める零検出を区別する。

## 図を更新する

型番ごとの `verification.md` が出典と操作の記録。本文に合わせて[描画データ](../../scripts/usage_diagrams.txt)を編集する。「動作確認」の冒頭に同じディレクトリの `operation.png` を挿入する。代替テキストは `型番　表題` とし、間を全角空白で区切る。

```text
4051|共通端子の接続先を選ぶ|0 を選択,5 を選択,全経路を遮断|C:INH:L,L,H|C:CBA:000,101,101|O:共通端子:CH 0,CH 5,開放
```

閲覧に必要な画像はこのリポジトリに含まれる。再描画する場合だけ、同じ親ディレクトリに [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/design/usage.md) を用意し、そちらの手順でフォントと Pillow を準備する。次のコマンドは 4000SeriesCollection 直下で実行する。

```text
python ../7400SeriesCollection/scripts/make_usage_diagrams.py --root . --apply
python ../7400SeriesCollection/scripts/make_usage_diagrams.py --root . --check
python scripts/sync_collection.py
```

`--check` は型番の対応・画像リンク・表示幅・再描画した画素を検査する。本文との整合は別途読み合わせる。目次を更新する場合は `python scripts/sync_collection.py --apply` を実行する。照合記録と図は目次の自動生成対象に含めない。

比較図3枚は 7400SeriesCollection の `scripts/make_usage_comparisons.py` が描く。Chrome か Edge を環境変数 `CHROME_PATH` に指定し、7400SeriesCollection 直下で `python scripts/make_usage_comparisons.py` を実行すると、このリポジトリの `docs/design/images/` に PNG を置く。描く値はスクリプトの中に持つので、照合記録を変えたときは読み合わせる。
