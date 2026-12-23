# AI Usage Declaration

Allowed: help writing/debugging code, help understanding material.
Forbidden: AI-generated required photos, AI-written failure-case analysis, AI-written hypothesis-vs-result comparison.

| Tool (name + version) | Purpose                                   | Main prompt                                                                                                                                                                                                               | Part from AI (file + lines / report section)                                                               | What I changed and why                                                                                                  |
| --------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Claude (Sonnet 5.5)   | Project skeleton, helper code             | Read my lecturer's brief PDF and make explain it to me what should i do. make a step by step on what i need to do from start to finish. make the all folder and file template. you make the code and i make the analysis. | All code were written by my AI. All project file template were made by my AI                               | I fill all the empty template my AI made like the LOGBOOK and REPORTS.                                                  |
| Claude (Sonnet 5.5)   | Colab notebooks and per-image helper code | Make the Colab notebook that runs LaMa and Stable Diffusion Inpainting on my 512x512 images and masks, times each run and saves the output                                                                                | `notebooks/colab_deep_inpainting.ipynb`, `notebooks/colab_demo.ipynb`, `scripts/download_weights.py` | I ran them on a Colab T4 and reported the errors I got; the fixes are listed in the mandatory section below             |
| Claude (Sonnet 5.5)   | Explaining the code to me                 | Explain each file (masks, methods, metrics, ablation, figures, survey) and how LaMa, Telea and Stable Diffusion work, then quiz me                                                                                        | Explanations, a cheat sheet and quiz questions. No repo files                                              | I used them to learn the code so I can explain it in the demo myself                                                    |
| Claude (Sonnet 5.5)   | Checking numbers in my report             | Check my report sections 6 and 7 against `metrics.csv`, `ablation_telea.csv` and the survey tables                                                                                                                    | A list of wrong numbers and unclear sentences. It did not write my analysis                                | I corrected my own wording and claims (for example H1 LPIPS, the Q numbers, the 0.005 SSIM gap)                         |
| Claude (Sonnet 5.5)   | Slide draft and demo script               | Build the slide draft on the lecturer's template and an Indonesian script for the demo                                                                                                                                    | Slides layout, figures and tables, and the demo script text                                                | I fill the analysis boxes (hypothesis results, failure cases, AI-wrong case, conclusion) myself and edited the script  |

## Mandatory: at least one case where AI advice was wrong or imprecise

**Case 1: Colab install failed**

- What the AI suggested: install LaMa in Colab with `pip install simple-lama-inpainting`.
- How I detected it (test / visualization / documentation): the Colab cell stopped with a dependency error. The package pins an old Pillow version that does not match the Colab environment.
- How I fixed it: install the package with `--no-deps` and keep Colab's own Pillow.

**Case 2: Stable Diffusion changed pixels outside the hole**

- What the AI suggested: use the Stable Diffusion output image directly as the inpainting result.
- How I detected it (test / visualization / documentation): The cause is that SD re-encodes the whole image through its VAE.
- How I fixed it: paste the original pixels back outside the hole so that only the masked area comes from SD (the `paste_known` step). All three methods are scored this way.

**Case 3: Masks always at the centre in the Colab notebook**

- What the AI suggested: a Colab notebook that put every mask at the image centre.
- How I detected it (test / visualization / documentation): The local masks use the centres in `data/mask_centers.json`, so Colab and local results did not match.
- How I fixed it: the notebook now reads `data/mask_centers.json`, so all methods use the same hole.

## I can explain every line above

I can explain these functions line by line: `square_mask`, `damage` and `bbox` (`src/masks.py`), `telea`, `timed` and `load_precomputed` (`src/methods.py`), `psnr`, `ssim`, `lpips_dist` and `evaluate` (`src/metrics.py`), and `run_one` and `main` (`run_all.py`).
