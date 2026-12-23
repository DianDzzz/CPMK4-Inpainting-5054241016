# CPMK 4 - Computational Photography (Image Inpainting)

Visi Komputer | Individual assignment

- Name: Muhammad Hadidan Nurhaunan
- NRP: 5054241016

## NRP assignment

| Digit | Value | Rule            | Result                                                                                                                                |
| ----- | ----- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| D1    | 6     | even -> Track I | Track I: Inpainting                                                                                                                   |
| D2    | 1     | 1 mod 3 = 1     | Third method: second deep inpainting model of my choice -> **Stable Diffusion Inpainting** (latent diffusion, text-conditioned) |
| D3    | 0     | 0 mod 3 = 0     | Square masks with area ratio 10%, 25%, 40%                                                                                            |

Methods compared: Telea (`cv2.INPAINT_TELEA`), LaMa (pretrained model), **Stable Diffusion Inpainting**.

## Photo permission statement

The photos I used are old family photos of my parents and their relatives. The people who appear are my father, my mother, my uncle, my aunt, my grandfather, my grandmother, and my cousin. They agreed verbally to the use of these photos for this assignment. The 7 respondents of the subjective survey were shown cropped versions of these photos.

## Data

- `data/raw/`: original photos (EXIF intact). Each photo is stored twice, under its number (`1.jpg`) and under its original camera name (`IMG20261218152050.jpg`), see the Image Map below. `22_frame_clarify.jpg` is the NRP frame with the correct date.
- `data/crops/`: the photos cropped to 1:1, plus the NRP frame of each shot (these frames carry the mistaken date, see the date note below).
- External data (if any) is prefixed `ext_` and used only for comparison.
- Ground truth = the original undamaged photo. Damage is applied by `src/masks.py`.
- Date note: the photos are re-photographs of old prints, taken on 18 December 2026 (see the EXIF `DateTimeOriginal`). My mother handwrote the NRP paper in the original shots and mistakenly wrote 28 December instead of 18 December. The EXIF date (18 December 2026) is the correct capture date. A new NRP paper with the correct date is photographed as `22_frame_clarify.jpg`.

## How to run

```bash
pip install -r requirements.txt
python scripts/prepare_images.py        # center-crop + resize raw photos to 512x512 -> data/eval/
python scripts/download_weights.py      # (Colab only) pretrained weights, not committed
python run_all.py                       # reproduces all tables and figures

# single image (used for the live demo):
python run_all.py --image path/to/img.jpg --mask path/to/mask.png
```

Deep models (LaMa and Stable Diffusion) run on Google Colab: see `notebooks/`. Their outputs are saved to `results/outputs/<method>/` and picked up by `run_all.py`.

## Design decisions

- All photos are center-cropped to a square and resized to 512x512 (`data/eval/`); every method runs on the same image.
- Stable Diffusion needs a text prompt: a short scene description per image (`data/prompts.json`). Telea and LaMa get no text, so Stable Diffusion has extra information.
- Mask positions: `data/mask_centers.json` gives a mask centre per image (texture or structure areas); images not listed use the centre. The same centre is used for 10%, 25% and 40%, and by all three methods.
- For every method the original pixels outside the hole are kept (the output is pasted back only inside the mask), because Stable Diffusion re-encodes the whole image through its VAE and would otherwise change pixels outside the mask. Metrics are therefore comparable.

## Files

- `LOGBOOK.md`, `HIPOTESIS.md` (committed before the experiments), `AI_DECLARATION.md`
- `src/`: masks, methods, metrics, ablation, figures, survey code. `scripts/`: image preparation and weight download
- `results/tables/`: metrics, ablation and survey tables. `results/figures/`: comparison grids and plots. `results/survey/`: survey images and answer key
- `data/respondents/`: survey responses (7 respondents)
- `notebooks/`: Colab notebooks (`colab_deep_inpainting.ipynb` for LaMa and Stable Diffusion, `colab_demo.ipynb` for a new image)

## Environment

Telea runs on my laptop (Windows, Python 3.10, Intel i7 CPU). LaMa and Stable Diffusion run on Google Colab with a T4 GPU. Seed 42. Model weights are not committed.

## Results and analysis

All numbers are measured inside the mask, mean over 13 images (PSNR in dB, higher is better; SSIM higher is better; LPIPS lower is better). Full table: `results/tables/metrics.csv`.

| Mask | Method | PSNR | SSIM | LPIPS | Time (s) |
| --- | --- | --- | --- | --- | --- |
| 10% | Telea | 16.39 | 0.437 | 0.598 | 0.046 |
| 10% | LaMa | 18.46 | 0.447 | 0.327 | 0.346 |
| 10% | SD | 17.34 | 0.396 | 0.319 | 7.779 |
| 25% | Telea | 14.35 | 0.436 | 0.639 | 0.112 |
| 25% | LaMa | 16.18 | 0.439 | 0.427 | 0.347 |
| 25% | SD | 15.01 | 0.374 | 0.394 | 7.773 |
| 40% | Telea | 13.89 | 0.443 | 0.676 | 0.176 |
| 40% | LaMa | 15.13 | 0.438 | 0.503 | 0.146 |
| 40% | SD | 13.64 | 0.360 | 0.461 | 7.801 |

Telea ran on my laptop CPU; LaMa and Stable Diffusion ran on a Colab T4.

**Survey.** 7 respondents x 13 picture questions = 91 votes for "which result looks most realistic" (shuffled order, no labels). Telea 3, LaMa 18, SD 70. By mask size (Telea / LaMa / SD): 10% 2/16/17, 25% 0/1/27, 40% 1/1/26.

### Ablation (Telea inpaintRadius = 1, 3, 5, 10, 20)

Figure: `results/figures/ablation_telea_radius.png`. I expected the best radius to be in the middle. The result: PSNR and SSIM are best at radius 20, LPIPS is best at radius 1 (lower is better), so my claim was wrong. Time goes from 0.014 s at radius 1 to 1.206 s at radius 20 for the 10% mask, and from 0.047 s to 4.125 s for the 40% mask.

The radius is the size of the pixel neighbourhood Telea averages. Averaging gives a blurry, smooth colour result, so more pixels counted gives better PSNR and SSIM. LPIPS compares features, and blur removes the detail in the photo, so LPIPS gets worse. The metrics conflict; for this ablation I trust LPIPS because it matched the survey ranking of human judgement. At 10% SSIM is almost flat from radius 3 to 10 and only 0.001 higher at radius 20.

### Hypothesis vs results (written by me, no AI; hypotheses in `HIPOTESIS.md`)

**H1, overall winner: wrong.** LaMa beat the other methods on PSNR and SSIM at 10% and 25%. At 40% LaMa lost SSIM to Telea but still won PSNR. For LPIPS, SD had the lowest value at all three mask sizes, so my LPIPS claim was wrong. Why: SD generates content with features similar to the ground truth, and LPIPS checks features, not single pixels (SD wins LPIPS on 7 of 13 images at 10% and on 10 of 13 at 25% and 40%). Telea beats LaMa on SSIM at 40% by only 0.005, because Telea fills pixels from their surroundings, which works reasonably when the values are averaged over 13 images.

**H2, mask size, texture vs structure: partly wrong.** Overall 10% recovered best and 40% is the blurriest (SD LPIPS goes from 0.319 to 0.461). Telea was not better on texture in my dataset: on image Q3 (two women on a patterned bed, 40%) the pattern is generated well by SD and Telea handles neither texture nor structure. On Q4 (10%, mask blocks a tree) SD was best and 4 of 7 respondents chose SD over LaMa. SD sometimes invents things, such as wrong colour and wrong facial features (Q5); respondents mostly picked SD because the others do not resemble the face, but the SD face is a hallucination. For structure I took Q8, the bridge: LaMa wins PSNR (16.42 against 14.41) and SSIM (0.555 against 0.522), but SD has the lower LPIPS (0.268 against 0.281) and the survey chose SD 6 of 7 times and LaMa once. So LaMa is better at structure on the pixel metrics only. SD may also have done better partly because it got a prompt, which I did not test.

**H3, metrics: mostly right.** My ranking against human judgement: 1. LPIPS, 2. PSNR, 3. SSIM. LPIPS has the same order as the survey (SD, then LaMa, then Telea). SSIM disagrees with the survey more than PSNR does, which I had not expected. Survey votes (Telea/LaMa/SD) were 2/16/17 at 10%, 0/1/27 at 25% and 1/1/26 at 40%. PSNR ranks Telea last at 10% and 25% but second at 40%. SSIM at 40% ranks Telea first and LaMa second. PSNR only checks single pixels, which cannot represent how good a picture looks.

**H4, ablation: wrong.** See the ablation above: the peak is at radius 20 for PSNR and SSIM and at radius 1 for LPIPS, not in the middle.

### Failure cases (written by me, no AI)

| Case | Image, method, mask | Figure | Cause (theory) | Proposed fix |
| --- | --- | --- | --- | --- |
| 1 | Image 06, Telea, 40% (LPIPS 0.791) | `results/figures/grids/06_40.png` | At 40% most of the hole has no known pixels nearby. Telea fills each pixel with a weighted average of known pixels near the edge and moves inward, so it can only spread existing colours, cannot create new detail, and gives broken streaks. | Increase the inpaint radius so more pixels are averaged. This smooths the streaks, but my ablation shows a larger radius is blurrier (worse LPIPS), so it hides the artifacts and does not bring back the content. |
| 2 | Image 03, LaMa, 40% (LPIPS 0.617) | `results/figures/grids/03_40.png` | The mask covers both bodies, so LaMa gets too little context to tell the people from the bed sheet and merges them into one texture. | Add a training reward (a loss term) for keeping a person's body separate from the bed sheet. |
| 3 | Image 08, SD, 40% (LPIPS 0.529) | `results/figures/grids/08_40.png` | My prompt for this image is only a general scene description, so nothing guides the faces, body poses and colours inside the hole, and SD hallucinates them. | Add more detail to this image's prompt in `data/prompts.json` (clothes, colours, number of people). |

### Loss design (Sub-CPMK 4.3)

Telea has no training loss, but averaging the known pixels near the edge has the same effect as minimising an L2 loss: the result is the mean of its neighbours, which is smooth and blurry. This matches my ablation, where a larger radius gave better PSNR and SSIM but worse LPIPS. LaMa is trained with a perceptual loss and an adversarial loss, which reward a result that looks plausible, not one that matches the real pixels. Its pretrained model was also not trained on old, faded photos like mine, so its results may be less accurate here, and a different reward in training could change this. This fits failure case 2. Stable Diffusion is trained with a denoising loss, so it generates from a learned prior and is not tied to the real pixels in the hole. That gives it the lowest LPIPS and the most survey votes, but it can hallucinate, as in failure case 3 where my general prompt gave it little guidance.

### Conclusion

- **Telea** cannot be trusted to rebuild texture when the texture is small or blurry in the photo.
- **LaMa** did not reconstruct my old, Indonesian-style photos well. It should do better if I train it myself, with my own loss or reward.
- **Stable Diffusion** is the best of the three so far. Its flaw is that the prompt must be specific.
- **Metrics:** each metric works on its own, but LPIPS is the best one for this assignment.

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

Numbers missing from the list (4, 7, 9, 14-18) are photos I took but did not use. They show strangers or relatives I do not know personally, and I do not have their permission to use their photos for this assignment.
