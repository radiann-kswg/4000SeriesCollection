# 4000 系の未設計型番（2026-12-15）

[公開マスター](../../overview/4000_series_ic_overview.json) 140 型番のうち、[タイル一覧](tiles/index.json) 1 設計で 1 型番を収録。残り **139 型番**。共通基板を含め `tiles[].parts` の和集合を使い、雛形や端子仕様のみの型番は未設計に含めた。DIP 品が存在しても接点数・世代・電源・入出力・表示負荷の照合が必要。全件が現行キャリアの対象になるわけではない。

[4030](README.md) の電圧・抵抗値は東芝 TC4030BP 用。残りはタイル用端子仕様が未作成。各実型番で [照合記録](../../usage/checklist.md) の電源・世代・端子・未使用入力処理・電流条件を確認する。アナログ端子や双方向端子には個別に回路方式の検討が必要。

## DIP 品あり（138 型番）

- `01_buffers_inverters`（13） 4009、4010、4041、4049、4050、4069、4502、4503、4504、4572、4584、40106、40109
- `02_nand_and_gates`（11） 4011、4012、4023、4068、4073、4081、4082、4085、4086、4093、40107
- `03_nor_or_gates`（8） 4000、4001、4002、4025、4071、4072、4075、4078
- `04_xor_xnor_gates`（2） 4070、4077
- `05_flipflops_latches`（12） 4013、4027、4042、4043、4044、4095、4096、4099、4508、4724、40174、40175
- `06_encoders_decoders`（12） 4028、4054、4055、4056、4511、4514、4515、4532、4543、4555、4556、40147
- `07_data_selectors_mux_demux`（8） 4019、4051、4052、4053、4067、4097、4512、40257
- `08_counters`（28） 4017、4018、4020、4022、4024、4026、4029、4033、4040、4045、4059、4060、4510、4516、4518、4520、4521、4522、4553、40102、40103、40110、40160、40161、40162、40163、40192、40193
- `09_registers`（13） 4006、4014、4015、4021、4031、4034、4035、4076、4094、4517、40100、40104、40194
- `10_arithmetic`（8） 4008、4032、4038、4057、4063、4554、4585、40181
- `11_error_detection_correction`（2） 4531、40101
- `12_memory_storage`（5） 4061、4580、40105、40108、40208
- `14_system_controllers_timing`（4） 4089、4527、4536、4541
- `15_interfaces_links`（1） 40117
- `16_analog_mixed_signal`（6） 4016、4046、4047、4066、4098、4538
- `18_carry_generators`（1） 40182
- `99_other`（4） 4007、4037、4048、4500

## DIP 品なし（1 型番）

- `09_registers`（1） 4062

## 再集計

リポジトリのルートで実行する。新規追加後は一覧を更新してから照合する。

```powershell
$tiles = (Get-Content -Raw -Encoding utf8 pcb-demo/_carrier/tiles/index.json | ConvertFrom-Json).tiles
$covered = $tiles.parts | Sort-Object -Unique
$rows = Get-Content -Raw -Encoding utf8 overview/4000_series_ic_overview.json | ConvertFrom-Json
$rows | Where-Object { $_.PartNumber -notin $covered } | Select-Object PartNumber, Category, isDIP
```
