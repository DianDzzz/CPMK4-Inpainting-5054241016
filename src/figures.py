"""Side-by-side grids (full image + zoom on the hole): damaged input, Telea, LaMa, SD, reference."""
import glob, os
import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .masks import bbox

COLS = [("damaged", "Input (damaged)"), ("telea", "Telea"), ("lama", "LaMa"), ("sd_inpaint", "SD Inpainting"), ("gt", "Reference")]


def _rgb(x):
    return cv2.cvtColor(x, cv2.COLOR_BGR2RGB)


def make_all(ratios):
    os.makedirs("results/figures/grids", exist_ok=True)
    for p in sorted(glob.glob("data/eval/*.png")):
        name = os.path.splitext(os.path.basename(p))[0]
        gt = cv2.imread(p)
        for r in ratios:
            tag = f"{name}_{int(round(r*100))}"
            mask = cv2.imread(f"data/masks/{tag}.png", 0)
            imgs = {"gt": gt, "damaged": cv2.imread(f"data/damaged/{tag}.png")}
            for m in ["telea", "lama", "sd_inpaint"]:
                imgs[m] = cv2.imread(f"results/outputs/{m}/{tag}.png")
            if mask is None or any(v is None for v in imgs.values()):
                print("grid skipped (missing file):", tag); continue
            y0, y1, x0, x1 = bbox(mask)
            pad = 24
            y0, x0 = max(0, y0 - pad), max(0, x0 - pad)
            y1, x1 = min(gt.shape[0], y1 + pad), min(gt.shape[1], x1 + pad)
            fig, ax = plt.subplots(2, 5, figsize=(15, 6.4))
            for j, (k, title) in enumerate(COLS):
                ax[0, j].imshow(_rgb(imgs[k])); ax[0, j].set_title(title)
                ax[1, j].imshow(_rgb(imgs[k][y0:y1, x0:x1]))
                for i in (0, 1):
                    ax[i, j].axis("off")
            fig.suptitle(f"Image {name}, mask {int(round(r*100))}%  (bottom row: zoom on the hole)")
            fig.tight_layout(); fig.savefig(f"results/figures/grids/{tag}.png", dpi=110); plt.close(fig)
