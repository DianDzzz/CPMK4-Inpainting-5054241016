"""One command reproduces all tables and figures from data/raw/.
  python run_all.py
  python run_all.py --image img.jpg --mask mask.png      # live-demo mode
"""
import argparse, glob, json, os, random
import cv2, numpy as np, pandas as pd

from src.masks import square_mask, damage
from src.methods import telea, timed, load_precomputed
from src.metrics import evaluate

SEED = 42
RATIOS = [0.10, 0.25, 0.40]
METHODS = ["telea", "lama", "sd_inpaint"]


def colab_time(method, name, ratio):
    p = "results/tables/colab_times.csv"          # written by the Colab notebook
    if not os.path.exists(p):
        return np.nan
    d = pd.read_csv(p, dtype={"image": str})          # keep "01" as text, otherwise it becomes 1 and never matches
    r = d[(d.method == method) & (d.image == name) & (abs(d.ratio - ratio) < 1e-6)]
    return float(r.time_s.iloc[0]) if len(r) else np.nan


def run_one(img, mask, name, ratio, rows):
    damaged = damage(img, mask)
    tag = f"{name}_{int(round(ratio*100))}"
    os.makedirs("data/masks", exist_ok=True); os.makedirs("data/damaged", exist_ok=True)
    cv2.imwrite(f"data/masks/{tag}.png", mask)          # saved for the survey, grids and demo mode
    cv2.imwrite(f"data/damaged/{tag}.png", damaged)
    outs = {}
    out, t = timed(telea, damaged, mask)
    outs["telea"] = (out, t)
    for m in ["lama", "sd_inpaint"]:
        pre = load_precomputed(m, name, ratio)
        if pre is not None:
            outs[m] = (pre, colab_time(m, name, ratio))
    for m, (out, t) in outs.items():
        os.makedirs(f"results/outputs/{m}", exist_ok=True)
        cv2.imwrite(f"results/outputs/{m}/{name}_{int(ratio*100)}.png", out)
        rows.append({"image": name, "ratio": ratio, "method": m, "time_s": t, **evaluate(out, img, mask)})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image"); ap.add_argument("--mask")
    a = ap.parse_args()
    random.seed(SEED); np.random.seed(SEED)
    rows = []
    if a.image:                                  # live-demo mode
        img = cv2.imread(a.image); mask = cv2.imread(a.mask, 0)
        run_one(img, mask, os.path.splitext(os.path.basename(a.image))[0], mask.mean() / 255, rows)
    else:
        centers = json.load(open("data/mask_centers.json")) if os.path.exists("data/mask_centers.json") else {}
        for p in sorted(glob.glob("data/eval/*.png")):
            img = cv2.imread(p); h, w = img.shape[:2]
            name = os.path.splitext(os.path.basename(p))[0]
            c = centers.get(name)                        # [row, column] fractions, None = image centre
            center = (int(c[0] * h), int(c[1] * w)) if c else None
            for r in RATIOS:
                run_one(img, square_mask(h, w, r, center), name, r, rows)
    os.makedirs("results/tables", exist_ok=True)
    pd.DataFrame(rows).to_csv("results/tables/metrics.csv", index=False)
    print(pd.DataFrame(rows).groupby(["method", "ratio"]).mean(numeric_only=True))
    if not a.image:                              # full run: ablation, grids and survey material
        from src import ablation, figures, survey
        centers = json.load(open("data/mask_centers.json")) if os.path.exists("data/mask_centers.json") else {}
        ablation.run(centers)
        figures.make_all(RATIOS)
        survey.make(RATIOS)
        from src import survey_tally
        survey_tally.run()                   # counts the votes in data/respondents/*.csv, if present


if __name__ == "__main__":
    main()
