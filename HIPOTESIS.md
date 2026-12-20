# HIPOTESIS

Commit date: 20 December 2026

## H1 - Which method wins overall, and why?

Given the mechanism, Telea will spread the current pixel inward meanwhile LaMa will learn the image in wide range and try recover what's inside the masked image and Stable Diffusion will make anew image based on it learned prior. From this, i guess that the best model will be LaMa at 10 and 25 mask size with LPIPS metrics because the image i will use is an old photo that have a bunch of desaturated color and some blurry object, so expanding current pixel inward and SD generating image from it learned thing might not work that well. i expect for LaMa to win on 40% size mask.

## H2 - Effect of mask size (10% / 25% / 40%)

Based on the picture, the smaller mask most likely will be blur less than the larger mask and what model will break from 3 different mask sizes. the 10% mask will most likely get recovered the best and 40% mask will most likely have a blurry result especially with the LaMa method and SD. It most likely beat the other 2 method but still have a big LPIPS value. Telea will most likely recover a blurred version and SD will invent something not related with the ground truth. For the texture and structure, i expect Telea to be handling texture better and LaMa handling structure better based on how they both works.

## H3 - Metrics

Which metric will agree and same as human judgement between PSNR, SSIM, and LPIPS and which not. From the mechanics of the metrics, PSNR only check a single pixel, SSIM check a patch of pixels, and LPIPS check it by passing the image to a neural network and learn from the object inside the picture, LPIPS compares Deep network features of the two images. From this understanding, LPIPS should hold the most accurate prediction and same as human eyes judgements. PSNR also will most likely disagree with human eyes.

## H4 - Ablation parameter

Try varying Telea inpaintRadius for 1, 3, 5, 10, and 20. i expect peak at a middle value where the smaller and higher value will be not that good than the value on the middle. I will compare all the 3 metrics, PSNR, SSIM, and LPIPS with 5 different value of inpaintRadius with all 3 different mask size from H2. The radius will most likely control the size of the circle where the circle will be used for its pixel regenerating from average value from the pixel inside the circle.

## Results vs hypothesis (fill AFTER experiments, by yourself)

| Hypothesis | Correct / wrong | Why |
| ---------- | --------------- | --- |
| H1         |                 |     |
| H2         |                 |     |
| H3         |                 |     |
| H4         |                 |     |


Note:

1. SD: Stable Diffusion
