"""Ablation: Telea inpaintRadius (1, 3, 5, 10, 20) on every image and mask ratio."""
import glob, json, os
import cv2, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .masks import square_mask, damage
from .methods import telea, timed
from .metrics import evaluate

RADII = [1, 3, 5, 10, 20]
RATIOS = [0.10, 0.25, 0.40]


def run(centers):
    rows = []
    for p in sorted(glob.glob("data/eval/*.png")):
        img = cv2.imread(p); h, w = img.shape[:2]
        name = os.path.splitext(os.path.basename(p))[0]
        c = centers.get(name)
        center = (int(c[0] * h), int(c[1] * w)) if c else None
        for r in RATIOS:
            mask = square_mask(h, w, r, center)
            dmg = damage(img, mask)
            for rad in RADII:
                out, t = timed(telea, dmg, mask, rad)
                rows.append({"image": name, "ratio": r, "radius": rad, "time_s": t, **evaluate(out, img, mask)})
    df = pd.DataFrame(rows)
    os.makedirs("results/tables", exist_ok=True); os.makedirs("results/figures", exist_ok=True)
    df.to_csv("results/tables/ablation_telea.csv", index=False)

    g = df.groupby(["ratio", "radius"]).mean(numeric_only=True).reset_index()
    fig, ax = plt.subplots(1, 3, figsize=(14, 4))
    for a, col, lab in zip(ax, ["lpips_mask", "psnr_mask", "ssim_mask"],
                           ["LPIPS in mask (lower is better)", "PSNR in mask, dB (higher is better)", "SSIM in mask (higher is better)"]):
        for r in RATIOS:
            s = g[g.ratio == r]
            a.plot(s.radius, s[col], marker="o", label=f"mask {int(r*100)}%")
        a.set_xscale("log"); a.set_xticks(RADII); a.set_xticklabels(RADII)
        a.set_xlabel("Telea inpaintRadius (px)"); a.set_ylabel(lab); a.grid(alpha=.3)
    ax[0].legend()
    fig.suptitle("Ablation: Telea inpaintRadius (mean over all images)")
    fig.tight_layout(); fig.savefig("results/figures/ablation_telea_radius.png", dpi=150); plt.close(fig)
    print(g.round(3).to_string(index=False))
    return df
