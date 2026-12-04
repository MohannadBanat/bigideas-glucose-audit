---
title: ""
---

QQDATEQQ

The Editors\
*PLOS Digital Health*

**Submission of a Research Article: "Temporal leakage inflates reported accuracy of wrist-wearable glucose estimation: A pre-registered re-evaluation"**

Dear Editors,

In February 2024 the U.S. Food and Drug Administration warned patients and clinicians not to use smartwatches or smart rings that claim to measure glucose without piercing the skin. Published reports of high accuracy for wrist-worn glucose estimation make such claims look credible. Our manuscript shows that, on the public dataset most used for this question, that accuracy comes from the evaluation design and not from the wrist signals.

**What we found.** Using the BIG IDEAs dataset (Dexcom G6 continuous glucose monitor and Empatica E4 wristband; 15 adults with high-normal glucose or prediabetes), we re-implemented a published model and compared it with shortcut-only and constant baselines. Under the published random split of readings, a model that knew only the participant and the time elapsed since the start of the recording outperformed the physiology model (R² 0.76 vs 0.61). With participants held out, which is the situation of any device meeting a new user, the physiology model's error (RMSE 22.1 mg/dL) was close to that of a constant prediction (23.3 mg/dL), and the wrist signals improved RMSE by only 0.39 mg/dL beyond time of day, meals, sex and HbA1c. A constant prediction placed 99.2% of readings in Clarke zones A and B, as did every model.

**Why PLOS Digital Health.** The journal publishes work on how digital health tools are built, evaluated and trusted. Our study is about the second and third of these: it shows how a common evaluation shortcut, mixing readings from the same people into training and test data, can make a wearable AI estimate look clinically usable when it carries almost no information about a new person's glucose. The finding concerns a consumer technology that patients can already buy, and it bears on how such claims should be judged by clinicians, regulators and developers.

**How it moves the field forward.** We name the shortcuts the inflated models exploit (position within a recording, not physiology), show that the Clarke error grid cannot separate a model from a constant in normoglycaemic cohorts, and end with five practices for validating wearable glucose estimation: participant-held-out evaluation, shortcut-only and constant baselines, caution with the Clarke grid, data-alignment checks and pre-registration. The work is fully open and reproducible: the analysis plan was registered before any model was trained (https://doi.org/10.17605/OSF.IO/CVFA3) and all eight registered tests are reported, including those not supported; the data are open on PhysioNet; code and all derived outputs are archived on Zenodo (https://doi.org/10.5281/zenodo.24448197); and reporting follows TRIPOD+AI (S1 Checklist). We expect these practices to apply to other non-invasive biomarker estimates from wearables, not only glucose.

We confirm that the manuscript is original, has not been published, and is not under consideration by any other journal. QQPRIORQQ The design follows our earlier pre-registered study of wearable stress detection (Abu Owida et al., Sensors 2026;26:7340), which is cited. All authors approved the submission. As a secondary analysis of public, de-identified data, the study required no new ethical approval.

Thank you for considering our manuscript.

Yours sincerely,

Hamza Abu Owida (corresponding author), Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan; QQEMAIL_HAOQQ\
Abdulmohsen Algarni (corresponding author), Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia; QQEMAIL_AAQQ\
On behalf of all authors: Mohannad Banat, Hamza Abu Owida, Ayoub Alsarhan, Dimah Al-Fraihat and Abdulmohsen Algarni
