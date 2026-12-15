"""東芝 TC4030BP の 5 V 展示タイル。隣の独立作業コピーの KiCad 作図関数を使う。"""
import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMON = ROOT.parent / "7400SeriesCollection"
sys.path.insert(0, str(COMMON / "scripts"))
import generate_specimen_tile as gt
from export_tile_catalog import describe_tile

CARRIER = ROOT / "pcb-demo/_carrier"
TILES = CARRIER / "tiles"
BOARD = TILES / "4030"
INDEX = TILES / "index.json"
RD, RL = 220, 15000
PARTS = {**gt.PARTS, "RD": (*gt.PARTS["RD"][:2], str(RD), "C22962"),
         "RL": (*gt.PARTS["RL"][:2], f"{RL // 1000}k", "C22809")}
MPNS = {**gt.MPN, "RD": ("UNI-ROYAL", "0603WAF2200T5E"), "RL": ("UNI-ROYAL", "0603WAF1502T5E")}


def design():
    p = gt.load_part("4030", root=ROOT, series="4000")
    if (p["n"], p["vcc"], p["gnd"]) != (14, 20, 7):
        raise ValueError("TC4030BP の電源配置と一致しない")
    directions = {1: "input", 2: "input", 3: "output", 4: "output", 5: "input", 6: "input",
                  14: "input", 15: "input", 16: "output", 17: "output", 18: "input", 19: "input"}
    if any(p["dirs"][k] != v or p["attrs"][k] for k, v in directions.items()):
        raise ValueError("TC4030BP の入出力構成と一致しない")
    p.update(input_pulldown=True, schematic_note=(
        "TC4030BP only: DIP-14 aligned to U1 pin 1. VDD = contact 20 (+5V), VSS = contact 7.\\n"
        f"Input: SPDT via {RD}R, {PARTS['RL'][2]} pull-down. Output: {PARTS['RL'][2]} and white LED to GND, lit on mismatch."))
    return p


def generate(p):
    lib = CARRIER / "Specimen.pretty"
    model = Path("Specimen.3dshapes") / (gt.SW_FP + ".step")
    (CARRIER / model.parent).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(COMMON / "pcb-demo/_carrier" / model, CARRIER / model)
    gt.make_switch_fp(lib)
    BOARD.mkdir(parents=True, exist_ok=True)
    stem = BOARD / "4030_tile"
    comps = gt.components(p)
    gt.write_sch(p, comps, stem.with_suffix(".kicad_sch"), parts=PARTS, mpns=MPNS)
    gt.write_pro(stem.with_suffix(".kicad_pro"), ROOT / "pcb-demo/_templates/blank.kicad_pro")
    gt.write_pcb(p, comps, stem.with_suffix(".kicad_pcb"), parts=PARTS, mpns=MPNS, spec_lib=lib)
    (BOARD / "fp-lib-table").write_text(gt.FP_TABLE, encoding="utf-8")
    INDEX.write_text(json.dumps(catalog(p), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def catalog(p):
    entry = describe_tile("4030", ["4030"], p, TILES, ROOT)
    entry.update(device="TC4030BP", supply_v=5, input_series_ohm=RD, pulldown_ohm=RL, led_ohm=RL)
    return {"schema_version": 1, "generator": "scripts/specimen_4030.py", "tiles": [entry]}


def check(p):
    data = catalog(p)
    if json.loads(INDEX.read_text(encoding="utf-8")) != data:
        raise ValueError("index.json を再生成すること")
    for key in ("board", "schematic"):
        if not (ROOT / data["tiles"][0][key]).is_file():
            raise FileNotFoundError(key)
    expected = {r: PARTS[k][1:] for r, k, _, dnp in gt.components(p) if not dnp and PARTS[k][3]}
    with (BOARD / "4030_bom.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            for ref in row["Designator"].split(","):
                if expected.pop(ref) != (row["Footprint"], row["Comment"], row["LCSC Part #"]):
                    raise ValueError(ref)
    if expected:
        raise ValueError(f"BOM に無い部品 {list(expected)}")
    print("4030: index and BOM OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    (generate if parser.parse_args().generate else check)(design())
