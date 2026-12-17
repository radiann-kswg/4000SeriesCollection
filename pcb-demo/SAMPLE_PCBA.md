# 4000 系展示用サンプル PCBA の設計手順

新規設計、再開、既存タイルの修正、発注前レビューに使う。作業場所は独立した 4000SeriesCollection のルート。[作業規則](../AGENTS.md) と [SOUL.md](../SOUL.md) を先に読む。

## 依頼文の例

> pcb-demo/SAMPLE_PCBA.md に従い、〈対象番号または未設計分〉の単体タイルを〈新規設計・再開・レビュー〉してください。
> 〈メーカー・実型番・外形、指定がなければ確認できた候補〉の根拠と保留理由を示し、設計分は回路図・基板・BOM・一覧・試験手順を揃えてください。
> 発注済みの版を保存し、検査結果と未確認事項を記録して変更目的ごとにローカルコミットしてください。発注・push・PR は行わないでください。

## 1. 対象を決める

1. `git status -sb` と [作業ログ](../work-in-progress/) の直近の「残課題」を確認する。他の作業者の差分、発注履歴、`ORDER.md` のある版を識別する。レビューだけなら生成を省き、保存済みデータを検査する。
2. [雛形と実配線の区別](README.md) → [照合項目](../usage/checklist.md) → [4030 の設計例](_carrier/README.md) を読む。汎用番号は `4[0-9]{3,4}` の文字列。`74HC4051` などは 7400SeriesCollection で扱う。
3. [未設計一覧](_carrier/remaining.md) は作成時点の記録。[マスター](../overview/4000_series_ic_overview.json) と [タイル一覧](_carrier/tiles/index.json) から下の PowerShell で候補を取り直す。`board` と `schematic` の実在・配線、BOM の有無を別途調べ、欠品は修復候補にする。雛形、最小デモ、pinspec だけの型番も未設計に含める。

```powershell
$master = Get-Content -Raw -Encoding utf8 overview/4000_series_ic_overview.json | ConvertFrom-Json
$tiles = (Get-Content -Raw -Encoding utf8 pcb-demo/_carrier/tiles/index.json | ConvertFrom-Json).tiles
$covered = @($tiles | ForEach-Object { $_.parts } | Sort-Object -Unique)
$missing = @($master | Where-Object { $_.PartNumber -notin $covered })
"設計 $($tiles.Count) 件、収録 $($covered.Count) 型番、未収録 $($missing.Count) 型番"
$missing | Select-Object PartNumber, isDIP, Category
```

共通設計は `parts` を展開して重複を除く。`isDIP` は候補を絞る参考に使い、実品の外形は別に確認する。入手済みの照合は候補選定に限りローカルで行う。台帳・写真・購入情報を公開物や外部サービスへ写さない。未入手品の資料収集や無断ダウンロードは行わない。

## 2. 工程ごとに使うスキル

着手する工程の `SKILL.md` を読む。一覧にない場合はローカルのプラグインも探す。ログには今回使った手順・対象・結果、代替検査と限界、対象外の理由を残す。過去の記録や CLI の実行だけで使用済みにしない。

| 工程 | 見る箇所と残す証拠 |
|---|---|
| mattpocock 系 | `writing-for-agents` で読み順と合格条件を明示。検査変更時は `tdd` で誤った端子名や旧 BOM を検出し、正しい例が通ることを試す。 |
| ponytail 系 | `ponytail-review` で端子仕様から生成器、実パッド、BOM、一覧まで追う。既存処理で足りる箇所と意図しない差分を調べる。 |
| kicad-happy 系 | `kicad`・`emc` で回路図と PCB を突き合わせ、給電、帰路、デカップリング、熱、実装と DNP を確認する。推定・解析対象外・実測を区別する。 |
| `$kicad-engineering` | **対象基板の ERC・DRC を一時コピーで確認し、元ファイルは変更しない。** 報告先は実行ごとにプロジェクト外に新設する。検査だけなら §5 の実行例も元の作業ツリーでは実行しない。対応する保存済みの回路図と基板に限り `drc --schematic-parity` を使う。 |
| emil-design-eng | 実寸の表裏、操作図、試験手順で型番 → 1 番 → 電源 → 極性 → 操作をたどる。Claude Design と連携する資料は元図・担当範囲と引き継ぎ記録を確認し、依頼・受領・反映を区別する。 |
| jlcpcb | `kicad-happy` 配下も探す。部品選定時から公式の基板・組立条件、実装区分、提出データを照合し、参照日と未確認点を記録する。条件が食い違う場合は現行の公式資料を優先する。 |

## 3. 世代と実型番を確かめる

1. [資料の出典](../datasheets/datasheet_sources.json) と `usage/parts/{番号}/verification.md` を開く。メーカー、接頭辞、A・B・UB、改訂、外形を区別する。`Verified` はマスターの照合状態。互換番号や同番号の別メーカー品から電源・端子・負荷を決めない。
2. メーカー資料の上面図、機能表、推奨動作条件、静特性、タイミング、未使用入力を確認する。画像資料は該当ページを目視する。OCR は検索に限る。URL、資料番号、改訂、ページ、参照日、確認方法、信頼度と根拠を残す。データブックは印刷・PDF 両ページを記す。85% 未満は目視確認を依頼し、未確定の型番は保留する。
3. [端子仕様の例](_carrier/pinspec/4030.json) に沿い `pcb-demo/_carrier/pinspec/{番号}.json` に `part`、`package_pins`、`source` と全ピンの `pins`（`name`・`dir`・必要な `attr`）を記す。VDD・VSS と追加電源、NC と未使用入力、入出力の向き、反転と有効レベルを区別する。
4. 推奨範囲から展示電圧を選ぶ。最悪条件でスイッチ両位置の VIH/VIL 余裕、切替中の浮き、入力漏れ、VOH/VOL と IOH/IOL、LED の Vf、抵抗公差、同時負荷とデカップリングを検討する。点灯電流の計算と輝度の実測を分ける。逐次回路は初期化と有効エッジ、遅延、入力の立上り・立下りも調べる。

## 4. 既存例と次の設計を分ける

### 4030 を検査・改版する場合

[東芝 TC4030BP の照合記録](../usage/parts/4030/verification.md) と [専用生成器](../scripts/specimen_4030.py) を使う。同じページの TI CD4030BE の例と区別する。東芝原図の画像照合と実測の残件は [再検査記録](../work-in-progress/2026-12-15_tile_silk.md) を確認する。

| 部位 | TC4030BP 専用の照合値 |
|---|---|
| 電源・外形 | 外部 5 V、C1 は 100 nF。50 mm 角、2 層、1.6 mm。DIP-14 を 300 mil の DIP-20 ソケットの 1 番側へ寄せ、14 番 VDD → 接点 20、7 番 VSS → 接点 7。接点 8～13 は空き。 |
| 8 入力 | `SWk` と直列 `R(20+k)` 220 Ω、接点側 `Rk` 15 kΩ プルダウン。入力の `Dk` は実装しない。H の公称値は 5 × 15000 / (15000 + 220) ≈ 4.93 V。 |
| 4 出力 | `Rk` 15 kΩ と白 LED。H で点灯。5 V、抵抗 −1%、Vf を 0 とした上限は 0.337 mA。4.7 kΩ に変更せず、輝度は試作で確認する。 |

### 別の番号を新規設計する場合

1. 共通作図関数は DIP-14/16/20、電源と接地を各 1 本とする。n 本の IC のピン i は前半が接点 k = i、後半が k = i + 20 − n。接点 20 の工具穴との干渉、クロック配置を確認する。双方向、アナログスイッチ、追加電源、対応外の外形は専用方式が決まるまで保留する。
2. 4030 の定数を他品に一括適用しない。新しい型番の端子・負荷を検証する生成処理を用意し、共通関数の前提と停止条件を確認する。接点 k と U1 パッド、スイッチ、抵抗、LED を対応させ、電源・空き・出力に入力駆動を載せない。回路、部品型番、ピンごとの期待値を記録する。
3. **複数設計を保持できるようにしてから追加する。** 現行の `specimen_4030.py --generate` は `tiles/index.json` 全体を 4030 の 1 件で書き直し、引数なしの検査もその 1 件との完全一致を求める。先に一覧の生成と検査を両方改め、追加・再生成で既存行が消えず、重複・欠落・旧 BOM を検出できることを試す。
4. `pcb-demo/_carrier/tiles/{番号}/` に `{番号}_tile.kicad_pro`、`.kicad_sch`、`.kicad_pcb`、`.kicad_dru`、`fp-lib-table`、`{番号}_bom.csv` を揃える。型番別の試験手順と一覧の `parts`、`contacts`、`assembled_refs`、実型番・電源・抵抗値を同期する。生成物は生成元で直す。

## 5. 依存関係と実行例

**このリポジトリだけで検査**。PowerShell、Python 3、KiCad 10 の `kicad-cli` を使う。以下はマスターと既存 4030 の検査。雛形の検査結果を流用しない。

```powershell
python scripts/check_overview.py
python scripts/sync_collection.py
$stem = 'pcb-demo/_carrier/tiles/4030/4030_tile'
New-Item -ItemType Directory -Force .temp/tile-check/4030 | Out-Null
kicad-cli sch erc --severity-all --exit-code-violations -o .temp/tile-check/4030/erc.rpt "$stem.kicad_sch"
kicad-cli pcb drc --severity-all --schematic-parity --exit-code-violations -o .temp/tile-check/4030/drc.rpt "$stem.kicad_pcb"
```

**共通処理を使う検査**。同じ親に独立した `7400SeriesCollection` を置く。`series4000/` サブモジュール内では作業しない。引数なしの `specimen_4030.py` も姉妹リポジトリを読み込む。KiCad 同梱 Python（`import pcbnew` が通る環境）と CLI を PATH に置き、各終了コードを確認する。共通処理の版を記録し、姉妹リポジトリがなければ未実施の項目を明示する。互換番号を変更した場合は両マスターを同時に更新し、末尾の `--crossref` で確認する。

```powershell
git -C ../7400SeriesCollection rev-parse --short HEAD
python ../7400SeriesCollection/scripts/check_specimen_tiles.py 4030
python scripts/specimen_4030.py
python ../7400SeriesCollection/scripts/audit_tile_assembly.py --via-gap --legend 4030
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
```

共通処理の参照先は姉妹リポジトリの `scripts/` にある。生成前に、`generate_specimen_tile.py` の `KICAD_FP` と `kicad_sch_gen.py` の `KICAD_LIB_DIR` が実際のフットプリント・シンボルの場所と一致するか確認する。現行の設定は Windows の KiCad 10.0 標準配置を前提とする。

**4030 の再生成のみ**。既存の注文版、他の設計、未コミット変更を保護する。下の操作はプロジェクト・共通部品・一覧を書き換える。UUID も変わり得る。`ORDER.md` による保護は検査時の BOM 転記に限る。実行後に上の検査を繰り返す。

```powershell
$index = Get-Content -Raw -Encoding utf8 pcb-demo/_carrier/tiles/index.json | ConvertFrom-Json
if ($index.tiles.Count -ne 1 -or $index.tiles[0].tile -ne '4030') { throw '一覧の保全が必要' }
python scripts/specimen_4030.py --generate
if ($LASTEXITCODE) { throw '生成失敗' }
python ../7400SeriesCollection/scripts/check_specimen_tiles.py --write-bom 4030
if ($LASTEXITCODE) { throw '検査または BOM 出力失敗' }
```

## 6. 設計、発注、実機を別々に判定する

- **単体の設計検査**　`--severity-all` で ERC、DRC、未配線、回路図との不一致（`--schematic-parity`）を各 0 件にする。`.temp/tile-check/` の報告を読み、除外・既知の警告・解析のスキップを記録する。`--write-bom` は合格した単体ごとに BOM を出力する。`ORDER.md` があれば一時 BOM と保存版を比較する。
- **実装**　BOM、一覧、PCB の上面実装 SMD の参照番号集合を一致させ、重複、値、フットプリント、LCSC 番号と実パッドのネットを確認する。DNP、手はんだの U1 ソケットと J1 ヘッダ、挿入 IC、穴、マークは実装対象から外す。
- **表示・製造余裕**　新版は文字高 1.0 mm、線幅とパッドからシルクまでの間隔は各 0.15 mm 以上。`.kicad_dru` を同梱する。`--legend` で端子の順と設定、`--via-gap` で実装パッド外接矩形からビア穴縁まで公称 0.10 mm 以上を検査する。後者はプロジェクトの追加条件。旧版は対象と結果を分ける。
- **目視**　表裏のシルクをマスク・外形と重ね、端子名、上線、和文、挿入方向、LED 極性、操作時の干渉を実寸で確認する。スイッチの STEP は概形。ランド・穴・高さは寸法図と照合する。表示だけの修正なら銅箔・穴・部品位置・ネットと BOM が不変か比較する。
- **発注前**　[キャリアの発注手順](_carrier/README.md) から 74 系のチェックリストを対象の `ORDER.md` に複製する。A・C は対象の入力回路と抵抗値、F は型番別試験に読み替える。4030 のクロック検査は適用外。発注前の A（設計）、B（検証）、C（部品）、D（製造データ）、E（見積・先行試作の条件）を確認する。該当項目に未確認があれば発注保留。適用外は理由を添える。
- **JLCPCB**　[基板](https://jlcpcb.com/capabilities/Capab)・[組立](https://jlcpcb.com/capabilities/pcb-assembly-capabilities)・[工具穴](https://jlcpcb.com/help/article/how-to-add-tooling-holes-for-pcb-assembly-order) の現行条件で外形・層・厚さ・配線幅・間隔・穴径・マスク開口を照合する。上面 SMD の単体は Economic 候補。見積時にメーカー型番、Basic / Extended、LCSC と実装側の在庫、追加費用を再確認する。
- **製造データ**　依頼範囲なら Gerber・ドリル ZIP、実装 BOM、CPL を同じ版から作る。BOM の `Comment`・`Footprint`・`LCSC Part #` を照合し、`Designator` を個別に展開して CPL と両方向で不足・余分・重複を照合する。`Mid X`・`Mid Y`、原点、単位、`Layer`、`Rotation`、LED カソード、スイッチと IC の向きを原図・実パッド・プレビューで確認する。ログイン・発注・支払いは所有者が行う。
- **試作後 F**　[4030 の試験例](../usage/parts/4030/01_xor_tile.md) では 4 組それぞれに 00・01・10・11 を与え、不一致で点灯するか調べる。未解決の異常がある場合は通電を保留する。無給電で短絡・導通・極性を確認し、IC なしで供給電圧と入力を測り、電源を切って挿入する。期待値、シミュレーション、実測電圧・表示・タイミングを分ける。未通電なら動作は未確認とする。

## 7. 引き継ぎとコミット

1. 現物の報告は対象の版・現象・根拠を記録し、同種の基板も調べる。発注時点のデータを保存し、対策を次版に入れ、同じ検査で比較する。
2. 一覧と未設計表、関連 README の件数を照合する。`work-in-progress/YYYY-MM-DD_*.md` に目的・変更点・コマンド・ツールの版・件数と根拠を書き、末尾を「残課題」にする。[設計記録](../work-in-progress/2026-12-15_sample_pcba.md)・[再検査記録](../work-in-progress/2026-12-15_tile_silk.md) は記入例。
3. 変更目的ごとに検証し、生成元と対応する設計・BOM・一覧・試験・説明を一緒にコミットする。`git add -- <対象パス>` の後、`git diff --cached --check` と `git diff --cached` で対象を確認する。`git commit -m "<変更目的>" -- <対象パス>` で無関係な変更を含めずに記録し、`git log -1 --oneline` と `git status -sb` で履歴・残差分を確かめる。push・PR は個別の依頼に限る。

| タイル／実型番・版 | 照合資料・ページ | ERC／DRC／未配線／不一致 | BOM・一覧・実装数 | 発注 A～E | 実機 F | 保留理由・再開条件 |
|---|---|---|---|---|---|---|
| 〈対象〉 | 〈根拠〉 | 〈件数または未実施〉 | 〈一致／差分〉 | 〈判定〉 | 〈未通電／測定記録〉 | 〈次に確かめる項目〉 |
