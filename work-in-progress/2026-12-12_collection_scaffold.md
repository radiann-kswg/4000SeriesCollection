# 分類・資料・配線確認・展示基板のひな壇

## 目的

7400SeriesCollection と同じ汎用型番から資料と作業場所を引けるようにする。レア度の調査は[ゲート類](2026-12-12_gates_rarity.md)と[残り112型番](2026-12-12_rarity.md)に記録した。

## 変更点

- `scripts/sync_collection.py` はマスターと出典を検査し、`overview/categories/`、`datasheets/4000_series_ic_datasheet_collection_status.json`、`usage/index.md`、型番別ページ、`pcb-demo/index.md` を生成する。既定は差分検査。分類別JSONはマスターの要素を保ち、機能未照合の項目は `_unverified.json` に隔離する。
- `usage/parts/{汎用型番}/` を固定の参照先とした。分類の確定時に移動する必要がない。自動生成のページと `usage/checklist.md` から作る手書きの記録を分離した。生成対象外になった旧分類は検出し、削除せず報告する。
- `scripts/check_datasheet_sources.py` は資料を取得し、PDF形式・SHA-256の一致を確認する。ページ画像の出力だけ PyMuPDF を使用。出典は公開資料の記録で、個人の台帳を参照しない。
- `pcb-demo/_templates/` は7400側のMITライセンスの雛形を基に、銘板と外形を整理した。回路、接点、配線、シルクは含まない。KiCad の一時ファイルと検査出力を `.gitignore` に追加した。
- `README.md` と `docs/design/collection.svg` に入口をまとめた。構造と仮想ICは姉妹リポジトリを参照する。

## 実行コマンド

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json
python scripts/sync_collection.py --apply
python scripts/sync_collection.py
python scripts/check_datasheet_sources.py --part 40x11 --download --page 1
python scripts/check_datasheet_sources.py --cached
python -m unittest discover -s scripts -v
```

全件の `--cached` には、事前に照合済みのPDFが必要。今回は調査で取得したPDFをSHA-256で照合してキャッシュに置いた。新規環境では `python scripts/check_datasheet_sources.py --download` を使用する。公開資料の改訂でハッシュが変わる場合がある。KiCadのコマンドは[展示基板の準備](../pcb-demo/README.md)を参照。

## 検証結果

- マスター140件、レア度140件、調査表との相違0件、7400側と一致27組。分類6種28件、機能未照合112件。型番別ページ140件。再生成差分0件。
- 出典116件、SHA-256でまとめたPDF87冊。キャッシュ照合エラー0件。40x11 でダウンロードと1ページ目のPNG出力を確認した。
- `scripts/test_collection.py` の8テストが成功。型番、互換番号、分類と収集状況、未照合の表示、出典、ハッシュ、手書き記録の保護、ローカルリンクを検査した。
- KiCad 10.0.3 で空の雛形のERC・DRCとも違反0件。実行環境でレジストリの作成・参照が拒否されたが、両方ともレポートを出力できた。実回路の試験は含まない。
- 展示基板の準備図はレンダリングし、型番の文字が重ならないよう修正した。ルートのREADMEには姉妹リポジトリと共通の基板風の概要図・互換番号図（docs/design/images）を配置した。

## 残課題

- 機能・分類の未照合112件を順次確認する。今回登録した出典はレア度調査用のため、機能照合時は既存の実型番を確認して重複を避ける。
- 配線や回路例は実型番・パッケージごとに資料を照合してから追加する。展示基板の設計、タイル、仮想ICの実装と動作検証は未着手。
- 姉妹リポジトリ側のサブモジュール追加と構造資料の作成は今回の対象外。
