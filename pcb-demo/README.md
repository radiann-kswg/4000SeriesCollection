# 展示基板の準備

ソケット式の単体タイルは [サンプル PCBA の設計手順](SAMPLE_PCBA.md) から始める。実型番の照合、新規設計、4030 の再生成、検査と発注前の確認を扱う。

[型番別の確認先](index.md)から出典を引ける。配線済みの試作設計は [4030 単体タイル](_carrier/README.md) と [機械可読一覧](_carrier/tiles/index.json) にある。未通電・発注保留。

![展示基板の準備の順。4011 を例に、照合の記録、雛形の複製、部品と配線の照合、一時コピーでの ERC・DRC と記録。発注は所有者が別に決める](../docs/design/images/pcb_demo_flow.png)

## KiCad の雛形

[空のプロジェクト](_templates/blank.kicad_pro)には、部品のない回路図と50 mm角の外形だけを用意した。KiCad 10 で読み込める。部品・電源・接点・定数の指定は含まない。製造には使用できない。

1. [照合記録](../usage/checklist.md)に、実型番・パッケージ・端子の向き・動作条件を記入する。
2. 型番固有の個別回路は `_templates/` から `pcb-demo/{分類}/{汎用型番}/` に複製する。ソケット式タイルは別に `_carrier/pinspec/` に端子仕様を記録してから `_carrier/tiles/` に生成する。
3. 実品に合うシンボル・フットプリントと配線を照合する。74系展示基板の電源や抵抗値、接点数を自動転用しない。
4. ERC・DRC、実寸での向きと干渉、負荷・タイミング、試作の実測を個別に記録する。

雛形の読み込み検査をリポジトリのルートから実行する。

```sh
kicad-cli sch erc --exit-code-violations -o pcb-demo/_templates/blank-erc.rpt pcb-demo/_templates/blank.kicad_sch
kicad-cli pcb drc --exit-code-violations -o pcb-demo/_templates/blank-drc.rpt pcb-demo/_templates/blank.kicad_pcb
```

空の雛形の検査結果から、実装後の回路の成立や発注可否は判断できない。
