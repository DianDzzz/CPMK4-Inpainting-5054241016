"""Resize the print crops to 512x512 and save them to data/eval/.
Input : data/crops/<N>_pic.jpg   (square crops of the old prints; originals in data/raw/ stay untouched)
Output: data/eval/<NN>.png       (NN = zero-padded N, e.g. 07.png)
The *_frame.jpg files (NRP paper) are not test images and are skipped.
All methods run on these 512x512 images so the comparison is fair."""
import glob, os, re, cv2

SIZE = 512
os.makedirs("data/eval", exist_ok=True)
for p in sorted(glob.glob("data/crops/*_pic.jpg")):
    name = os.path.basename(p)
    img = cv2.imread(p)
    if img is None:
        continue
    h, w = img.shape[:2]
    s = min(h, w)                      # crops are already square; this only guards against off-by-one pixels
    y0, x0 = (h - s) // 2, (w - s) // 2
    sq = img[y0:y0 + s, x0:x0 + s]
    out = cv2.resize(sq, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    n = int(re.match(r"(\d+)_pic", name).group(1))
    cv2.imwrite(f"data/eval/{n:02d}.png", out)
    print("saved", name, "->", f"data/eval/{n:02d}.png")
