import numpy as np
import cv2
from skimage.metrics import structural_similarity as ssim_fn

from .masks import bbox

_lpips_model = None


def psnr(a, b, mask=None):
    a = a.astype(np.float64); b = b.astype(np.float64)
    if mask is not None:
        sel = mask > 0
        mse = np.mean((a[sel] - b[sel]) ** 2)
    else:
        mse = np.mean((a - b) ** 2)
    return float("inf") if mse == 0 else 10 * np.log10(255.0 ** 2 / mse)


def ssim(a, b):
    h, w = a.shape[:2]
    win = min(7, h, w)
    win = win if win % 2 == 1 else win - 1
    return ssim_fn(a, b, channel_axis=2, data_range=255, win_size=win)


def lpips_dist(a_bgr, b_bgr):
    global _lpips_model
    import torch, lpips
    if _lpips_model is None:
        _lpips_model = lpips.LPIPS(net="alex")
    def prep(x):
        x = cv2.cvtColor(x, cv2.COLOR_BGR2RGB).astype(np.float32) / 127.5 - 1
        return torch.from_numpy(x).permute(2, 0, 1)[None]
    with torch.no_grad():
        return float(_lpips_model(prep(a_bgr), prep(b_bgr)))


def evaluate(result, gt, mask):
    """Metrics on the whole image and inside the mask (bounding-box crop for SSIM/LPIPS)."""
    y0, y1, x0, x1 = bbox(mask)
    rc, gc = result[y0:y1, x0:x1], gt[y0:y1, x0:x1]
    return {
        "psnr_full": psnr(result, gt),
        "psnr_mask": psnr(result, gt, mask),
        "ssim_full": ssim(result, gt),
        "ssim_mask": ssim(rc, gc),
        "lpips_full": lpips_dist(result, gt),
        "lpips_mask": lpips_dist(rc, gc),
    }
