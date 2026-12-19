# #1 型番から Chip Hippo のモデルを探す

最初に CD4000 収録範囲を確認した。46 種のうち公開マスター 140 番号と一致したのは 45 件。CD4528B はマスター外。番号の追加や別番号への読み替えは行わない。 2026-12-19 に上流の `src/web/scripts/catalog/index.js` の組み込み 117 件を family と id で照合した。番号一致は機能を調べる入口に限る。

![型番から Chip Hippo のモデルを探した結果（4000 系）](images/2026-12-19_lookup4000.png)

## 試す

[Chip Hippo 1.5.10](https://github.com/jfigge/chiphippo/tree/ee307e1d04f2046d4be370dc641b4cef68d9ad76) の外部作業コピーを使用する。Node.js 24.16.0 で確認。次はリポジトリ直下で初回に実行する。既に同じ版がある場合は、そのディレクトリを指定できる。指定先の JavaScript を実行するので、出所と版を確認する。

```sh
git clone https://github.com/jfigge/chiphippo ../chiphippo
git -C ../chiphippo checkout --detach ee307e1d04f2046d4be370dc641b4cef68d9ad76
```

```sh
node scripts/chiphippo.mjs ../chiphippo
node scripts/chiphippo.mjs ../chiphippo CD4030BE 4081 CD4069UBE CD4069BE 4008 4528
```

型番を省くと収録一覧を表示する。手元の刻印を一つずつ入力できる。台帳 JSON が所持情報の正本で、照合は公開マスターと引数だけを使う。所持品をまとめて外部へ送信せず、照合結果を台帳・マスターに保存しない。

汎用番号と CD 型番（B・UB、末尾 E 可）を受け付ける。CD4069UBE は CD4069UB の候補、CD4069BE は世代不一致、4008 は未収録。74 系互換番号を代用しない。 未収録はこの版の組み込みに限る。未対応表記は汎用番号を確認して引き直す。

## 図鑑から試作へ

[4030](../usage/parts/4030/4030.md) と [4081](../usage/parts/4081/4081.md) の使い方と [4030 の構造](../structures/parts/4030.md) を読む。 `structures/` はサブモジュールの初期化が必要。全候補の usage と parts のパスを確認した。

Emulator #1 の試作で CD4030B・CD4081B に同じ A、B を与えた。片方だけ 1 なら和、両方 1 なら桁上がりが点灯し、00 では消灯。モデル上の 4 通りを確認した。実物の端子・電源・駆動能力は実型番の資料で確認する。

GitHub の 7400SeriesStructure への改名も反映。AGENTS.md の参照名を更新。scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json で 27 組一致。

## 残課題

任意の検索補助に限定する案。外部カタログの版変更時は再照合する。メーカー表記の拡大、常設導入、公開・再配布は未決定。
