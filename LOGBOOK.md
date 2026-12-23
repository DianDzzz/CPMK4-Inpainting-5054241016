# LOGBOOK

| Date | What I tried | Result | Next decision |
| --- | --- | --- | --- |
| 2026-12-13 | Read the assignment PDF, computed my NRP assignment (Track I, SD Inpainting, square masks 10/25/40%), created the project skeleton and report | Skeleton, Colab notebook and report draft ready | Write HIPOTESIS.md and commit it before any experiment |
| 2026-12-16 | Re-read the full brief, checked what is built against it, chose old-photo restoration as the scenario (may switch to object removal), added missing tasks to the tracker | Gaps found: demo-ready pipeline, one-command reproduction, survey and grid scripts | Write the hypothesis, commit, then photos |
| 2026-12-20 | Done writting all hypothesis and take 22 pictures from my mom. | HIPOTESIS.md and revised README.md | crop picture, run Telea on pc, and run LaMa and SD on collab environment. |
| 2026-12-21 | Cropped all 21 picture from mother and drop picture 22 because the photo is a group photo. | all photo now on crop folder | make new frame for clarifying my mom typo on writting the date and fill prompts.josn for SD |
| 2026-12-21 | Photo a new frame for clarifying | new photo named 22_frame_clarify.jpg exist in crops folder | prepare images |
| 2026-12-21 | done preparing image, decided to only use 13 of 22 because some photo featuring strangers and not a family member, and run Telea on local | metrics.csv result | run LaMa and SD on collab environment |
| 2026-12-21 | Run LaMa and SD on collab and also add the mask and damaged version of picture | the metrics, PSNR, SSIM, and LPIPS value that are ready to compare and analyzed | make an ablation run for for H4 |
| 2026-12-21 | run the ablation with run_all.py on local | get the result and the image for survey later | make a google form for human eye judgement and take the data and anayzed it with the metrics i have and make a cunclussion based on the hypothesis |
| 2026-12-21 | share the gform and wait for friend to fill it | the survey results | make an analysis of the model output, PSNR, SSIM, and LPIPS value and with a human eye judgements. |
| 2026-12-22 | commit all change after the survey data arrived | new value on metrics.csv after the human eye judgements | Prepare for tomorrow demo and make an analysis of the results |
| 2026-12-23 | Fixed README, did the live demo with the assistant lecturer, wrote failure cases, hypothesis vs results and loss-design analysis in my own words, moved the analysis into the slides and README | Demo done. Analysis written | Finish slides, record demo video, final push and submission |
