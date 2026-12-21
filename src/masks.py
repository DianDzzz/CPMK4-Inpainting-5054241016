import numpy as np


def square_mask(h, w, area_ratio, center=None):
    """Binary mask (uint8, 255 = hole) with a square covering ~area_ratio of the image."""
    side = int(round(np.sqrt(area_ratio * h * w)))
    side = min(side, h, w)
    cy, cx = center if center else (h // 2, w // 2)
    y0 = int(np.clip(cy - side // 2, 0, h - side))
    x0 = int(np.clip(cx - side // 2, 0, w - side))
    m = np.zeros((h, w), np.uint8)
    m[y0:y0 + side, x0:x0 + side] = 255
    return m


def damage(img_bgr, mask):
    """Return the damaged image (hole filled with black)."""
    out = img_bgr.copy()
    out[mask > 0] = 0
    return out


def bbox(mask):
    ys, xs = np.where(mask > 0)
    return ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
