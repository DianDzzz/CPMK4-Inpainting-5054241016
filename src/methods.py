import time
import cv2


def telea(img_bgr, mask, radius=3):
    return cv2.inpaint(img_bgr, mask, radius, cv2.INPAINT_TELEA)


def timed(fn, *args, **kw):
    t = time.perf_counter()
    out = fn(*args, **kw)
    return out, time.perf_counter() - t


# Deep models run on Google Colab (see notebooks/). They save results to
# results/outputs/<method>/<image>_<ratio>.png ; load_precomputed() reads them back.
def load_precomputed(method, name, ratio):
    import os
    p = f"results/outputs/{method}/{name}_{int(ratio*100)}.png"
    return cv2.imread(p) if os.path.exists(p) else None
