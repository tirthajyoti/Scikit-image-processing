from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest

ROOT = Path(__file__).resolve().parents[1]

def run(name, monkeypatch):
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(plt, "show", lambda: plt.close("all"))
    n = {}
    try:
        for cell in json.loads((ROOT/name).read_text())["cells"]:
            if cell["cell_type"] == "code":
                exec("".join(cell["source"]), n)
        return n
    finally:
        plt.close("all")

def test_ssim(monkeypatch):
    n = run("Structural_similarity_index.ipynb", monkeypatch)
    assert n["mse_none"] == 0
    assert n["ssim_none"] == pytest.approx(1)
    assert n["mse_noise"] > 0 and n["ssim_noise"] < 1
    assert n["mse_const"] == pytest.approx(np.mean((n["img"]-n["img_const"])**2))

def test_skeleton_3d(monkeypatch):
    n = run("Skeletonize.ipynb", monkeypatch)
    assert n["volume"].shape == n["skeleton_volume"].shape
    assert 0 < n["skeleton_volume"].sum() < n["volume"].sum()
    assert np.all(n["skeleton_volume"] <= n["volume"])

def test_geometry(monkeypatch):
    n = run("Marching_cubes.ipynb", monkeypatch)
    assert n["verts"].shape[1] == n["faces"].shape[1] == 3
    assert n["faces"].min() >= 0 and n["faces"].max() < len(n["verts"])

def test_threshold(monkeypatch):
    n = run("skimage_getting_started.ipynb", monkeypatch)
    assert n["bw"].dtype == bool
    assert n["bw"].shape == n["image"].shape

def test_notebook_inventory():
    assert len(list(ROOT.glob("*.ipynb"))) >= 34
