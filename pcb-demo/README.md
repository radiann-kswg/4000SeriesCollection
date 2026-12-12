# 展示基板の準備

[型番別の確認先](index.md)から出典と配線記録を確認する。現段階で配線を照合した基板はない。

![40x11を例に、実型番から資料と配線を確認し展示基板を準備する](../docs/design/collection.svg)

## KiCad の雛形

[空のプロジェクト](_templates/blank.kicad_pro)には、部品のない回路図と50 mm角の外形だけを用意した。KiCad 10 で読み込める。部品・電源・接点・定数の指定は含まない。製造には使用できない。

1. [照合記録](../usage/checklist.md)に、実型番・パッケージ・端子の向き・動作条件を記入する。
2. 回路を確認した後、`_templates/` の3ファイルを `pcb-demo/{分類}/{汎用型番}/` に複製し、拡張子の前の `blank` を同じ汎用型番に揃える。KiCadで開き、プロジェクト名と表題を更新する。
3. 実品に合うシンボル・フットプリントと配線を照合する。74系展示基板の電源や抵抗値、接点数を自動転用しない。
4. ERC・DRC、実寸での向きと干渉、負荷・タイミング、試作の実測を個別に記録する。

雛形の読み込み検査をリポジトリのルートから実行する。

```sh
kicad-cli sch erc --exit-code-violations -o pcb-demo/_templates/blank-erc.rpt pcb-demo/_templates/blank.kicad_sch
kicad-cli pcb drc --exit-code-violations -o pcb-demo/_templates/blank-drc.rpt pcb-demo/_templates/blank.kicad_pcb
```

空の雛形の検査結果から、実装後の回路の成立や発注可否は判断できない。
