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
- Date note: the photos are re-photographs of old prints, taken on 18 December 2026 (see the EXIF `DateTimeOriginal`). My mother handwrote the NRP paper in the original shots and mistakenly wrote 28 December instead of 18 December. The EXIF date (18 December 2026) is the correct capture date. A new NRP paper with the correct date is photographed as `23.jpg`.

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

- Mask positions: `data/mask_centers.json` gives a mask centre per image (texture or structure areas); images not listed use the centre. The same centre is used for 10%, 25% and 40%, and by all three methods.
- For every method the original pixels outside the hole are kept (the output is pasted back only inside the mask), because Stable Diffusion re-encodes the whole image through its VAE and would otherwise change pixels outside the mask. Metrics are therefore comparable.

## Files

LOGBOOK.md, HIPOTESIS.md, AI_DECLARATION.md, src/, scripts/, results/

## Environment

Python 3.10 (64-bit), Windows, CPU Intel I7/GPU RTX 3050/Google Collab Environment with T4 GPU

## Image Map

1. 1.jpg = IMG20261218152050
2. 2.jpg = IMG20261218152240
3. 3.jpg = IMG20261218152348
4. 5.jpg = IMG20261218152550
5. 6.jpg = IMG20261218152642
6. 8.jpg = IMG20261218152806
7. 10.jpg = IMG20261218153033
8. 11.jpg = IMG20261218153151
9. 12.jpg = IMG20261218153238
10. 13.jpg = IMG20261218153309
11. 19.jpg = IMG20261218153757
12. 20.jpg = IMG20261218153844
13. 21.jpg = IMG20261218153909
