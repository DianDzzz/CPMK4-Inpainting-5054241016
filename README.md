# CPMK 4 - Computational Photography (Image Inpainting)

Visi Komputer | Lecturer: Anny Yuniarti | Individual assignment

- Name: Muhammad Hadidan Nurhaunan
- NRP: 5054241016

## NRP assignment

| Digit | Value | Rule            | Result                                                                                                                                |
| ----- | ----- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| D1    | 6     | even -> Track I | Track I: Inpainting                                                                                                                   |
| D2    | 1     | 1 mod 3 = 1     | Third method: second deep inpainting model of my choice -> **Stable Diffusion Inpainting** (latent diffusion, text-conditioned) |
| D3    | 0     | 0 mod 3 = 0     | Square masks with area ratio 10%, 25%, 40%                                                                                            |

Methods compared: Telea (`cv2.INPAINT_TELEA`), LaMa (pretrained), **Stable Diffusion Inpainting**.

## Photo permission statement

The photo i used are photo of my parents and their cousin and i have their concern for using them.

## Data

- `data/raw/`: original photos (EXIF intact) + one NRP frame photo per photo.
- External data (if any) is prefixed `ext_` and used only for comparison.
- Ground truth = the original undamaged photo. Damage is applied by `src/masks.py`.

## How to run

```bash
pip install -r requirements.txt
python scripts/prepare_images.py        # center-crop + resize raw photos to 512x512 -> data/eval/
python scripts/download_weights.py      # (Colab only) pretrained weights, not committed
python run_all.py                       # reproduces all tables and figures
# single image (used for the live demo):
python run_all.py --image path/to/img.jpg --mask path/to/mask.png
```

Deep models (LaMa, second model) run on Google Colab: see `notebooks/`. Their outputs are saved to `results/outputs/<method>/` and picked up by `run_all.py`.

## Design decisions

- All photos are center-cropped to a square and resized to 512x512 (`data/eval/`); every method runs on the same image.
- Stable Diffusion needs a text prompt: a short scene description per image (`data/prompts.json`). Telea and LaMa get no text, so SD has extra information. [lorem].

## Files

LOGBOOK.md, HIPOTESIS.md, AI_DECLARATION.md, src/, scripts/, results/

## Environment

Python 3.10 (64-bit), Windows, CPU Intel I7/GPU RTX 3050/Google Collab Environment with T4 GPU
