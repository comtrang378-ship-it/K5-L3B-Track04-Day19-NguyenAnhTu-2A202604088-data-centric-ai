"""Lightweight smoke demo for helper functions in lab_day19_student.ipynb.
Run from the repo root: python demo_day19/run_demo.py
No VisDrone download, OpenCV, Ultralytics, or CUDA is needed.
"""
import ast
import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "lab_day19_student.ipynb"

def load_function(name, namespace):
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell.get("source", []))
        if f"def {name}(" not in source:
            continue
        tree = ast.parse(source)
        node = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == name)
        exec(compile(ast.Module(body=[node], type_ignores=[]), str(NOTEBOOK), "exec"), namespace)
        return
    raise LookupError(f"Function not found: {name}")

G = {
    "np": np, "random": random, "Counter": Counter, "defaultdict": defaultdict,
    "hashlib": hashlib, "json": json,
    "LOP": {0: "person", 1: "two_wheeler", 2: "other_vehicle"},
    "ANH_SANG_PHIEN": {"P01": "day", "P02": "day", "P03": "day", "P04": "night", "P05": "night", "P06": "night"},
}
FUNCTIONS = ("phien_chong", "chia_theo_phien", "kiem_hinh_hoc", "cat_vao_anh", "lat_ngang_yolo", "chon_ket_hop", "bootstrap_phien", "bam_noi_dung")
for fn in FUNCTIONS:
    load_function(fn, G)

def check(name, ok):
    assert ok, "FAIL: " + name
    print("PASS  " + name)

rows = {"a": {"phien": "P01", "tap": "train"}, "b": {"phien": "P01", "tap": "val"}, "c": {"phien": "P02", "tap": "train"}, "d": {"phien": "P03", "tap": "val"}}
check("detect overlapping session", G["phien_chong"](rows) == {"P01": ["train", "val"]})
split_a = G["chia_theo_phien"](rows, 0.34, seed=7)
split_b = G["chia_theo_phien"](rows, 0.34, seed=7)
check("session split deterministic and complete", split_a == split_b and set(split_a) == {"P01", "P02", "P03"})

bad = [(9, .5, .5, .2, .2), (0, .5, .5, .0001, .4), (1, .99, .5, .2, .4)]
check("geometry catches invalid class, degenerate and out-of-bounds boxes", G["kiem_hinh_hoc"](bad, 100, 100) == [(0, "lop_khong_hop_le"), (1, "hop_suy_bien"), (2, "tran_bien")])
clipped = G["cat_vao_anh"]((0, .98, .5, .2, .4))
check("clip box into normalized image", np.allclose(clipped, (0, .94, .5, .12, .4)))
flipped = G["lat_ngang_yolo"]([(1, .2, .4, .1, .3)])
check("flip normalized x center", np.allclose(flipped[0], (1, .8, .4, .1, .3)))

pool = {f"U{i:02d}": {"phien": f"P{(i % 4) + 1:02d}", "bat_dinh": None if i % 3 == 0 else i / 20} for i in range(16)}
selected = G["chon_ket_hop"](pool, 8, tran_moi_phien=2, phan_ngau_nhien=.25, seed=3)
counts = Counter(pool[x]["phien"] for x in selected)
check("pool chooser returns 8 unique IDs under session cap", len(selected) == 8 and len(set(selected)) == 8 and max(counts.values()) <= 2)

frames = [{"phien": f"P{i}", "tp": 5, "fn": 5} for i in range(4)]
ci = G["bootstrap_phien"](frames, ["tp"], ["tp", "fn"], n=300, seed=0)
check("session bootstrap returns expected 0.5 recall interval", np.allclose(ci, (.5, .5)))
records = {"img-a": {"tap": "train", "nhan": [[0, .5, .5, .2, .2]]}, "img-b": {"tap": "val", "nhan": []}}
check("manifest hash ignores record insertion order", G["bam_noi_dung"](records) == G["bam_noi_dung"](dict(reversed(list(records.items())))))

print(f"\nDemo passed: {len(FUNCTIONS)} notebook functions loaded; all synthetic checks passed.")
print("Skipped do_sang and dhash: OpenCV (cv2) is not installed in this environment.")
print("This does not validate VisDrone data, model training, CUDA, or submission JSON generation.")
