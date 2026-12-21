"""Builds the human-judgement survey: one image per question (damaged input + options A/B/C (order shuffled) + the original as a labelled reference, not an option)."""
import csv, glob, os, random
import cv2
import numpy as np

METHODS = ["telea", "lama", "sd_inpaint"]
SEED = 42
TILE = 360


def _label(img, text):
    img = img.copy()
    cv2.rectangle(img, (0, 0), (img.shape[1], 34), (255, 255, 255), -1)
    cv2.putText(img, text, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2, cv2.LINE_AA)
    return img


def make(ratios):
    rng = random.Random(SEED)
    os.makedirs("results/survey", exist_ok=True)
    names = [os.path.splitext(os.path.basename(p))[0] for p in sorted(glob.glob("data/eval/*.png"))]
    key = []
    for i, name in enumerate(names):
        r = ratios[i % len(ratios)]                     # rotate 10 / 25 / 40 % over the images
        tag = f"{name}_{int(round(r*100))}"
        dmg = cv2.imread(f"data/damaged/{tag}.png")
        outs = {m: cv2.imread(f"results/outputs/{m}/{tag}.png") for m in METHODS}
        if dmg is None or any(v is None for v in outs.values()):
            print("survey question skipped (missing file):", tag); continue
        order = METHODS[:]; rng.shuffle(order)
        tiles = [_label(cv2.resize(dmg, (TILE, TILE), interpolation=cv2.INTER_AREA), "Damaged input")]
        for letter, m in zip("ABC", order):
            tiles.append(_label(cv2.resize(outs[m], (TILE, TILE), interpolation=cv2.INTER_AREA), f"Option {letter}"))
        gt = cv2.imread(f"data/eval/{name}.png")
        tiles.append(_label(cv2.resize(gt, (TILE, TILE), interpolation=cv2.INTER_AREA), "Original (reference)"))
        q = len(key) + 1
        cv2.imwrite(f"results/survey/Q{q:02d}.png", np.hstack(tiles))
        key.append({"question": f"Q{q:02d}", "image": name, "ratio": r, "A": order[0], "B": order[1], "C": order[2]})
    with open("results/survey/answer_key.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["question", "image", "ratio", "A", "B", "C"])
        w.writeheader(); w.writerows(key)
    print(f"survey: {len(key)} questions written to results/survey/")
