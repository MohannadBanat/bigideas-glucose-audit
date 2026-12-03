---
title: ""
---

QQDATEQQ

Dr Allan F. Simpao\
Editor-in-Chief, *Journal of Medical Systems*

**Submission of a Research article: "Temporal Leakage Inflates Reported Accuracy of Wrist-Wearable Glucose Estimation: A Pre-Registered Re-Evaluation"**

Dear Dr Simpao,

Health systems, clinicians and regulators increasingly have to judge AI-based estimates that come from consumer wearables. In February 2024 the U.S. Food and Drug Administration warned patients and clinicians not to use smartwatches or smart rings that claim to measure glucose without piercing the skin. Published reports of high accuracy for wrist-worn glucose estimation make such claims look credible. Our manuscript shows that, on the public dataset most used for this question, that accuracy comes from the evaluation design and not from the wrist signals.

Using the BIG IDEAs dataset (Dexcom G6 continuous glucose monitor and Empatica E4 wristband; 15 adults with high-normal glucose or prediabetes), we re-implemented a published model and compared it with shortcut-only and constant baselines. Under the published random split of readings, a model that knew only the participant and the time elapsed since the start of the recording outperformed the physiology model (R² 0.76 vs 0.61). With participants held out, which is the situation of any deployed device meeting a new user, the physiology model's error (RMSE 22.1 mg/dL) was close to that of a constant prediction (23.3 mg/dL), and the wrist signals improved RMSE by only 0.39 mg/dL beyond time of day, meals, sex and HbA1c. A constant prediction placed 99.2% of readings in Clarke zones A and B, as did every model.

We believe the work fits the journal's focus on how health information systems are evaluated before they are used. It is not a comparison of algorithms on one dataset: it shows which evaluation designs let an AI estimate look clinically usable when it is not, and it ends with five practices for anyone validating or procuring wearable glucose estimation (participant-held-out evaluation, shortcut-only and constant baselines, caution with the Clarke grid, data-alignment checks and pre-registration). The analysis plan was registered before any model was trained (https://doi.org/10.17605/OSF.IO/CVFA3), and all eight registered tests are reported, including those not supported. Data are open on PhysioNet, code and all derived outputs are archived on Zenodo (https://doi.org/10.5281/zenodo.24448197), reporting follows TRIPOD+AI (Online Resource 2), and calibration and a model card are provided (Online Resource 1).

We confirm that the manuscript is original, has not been published, and is not under consideration by any other journal. QQPRIORQQ The design follows our earlier pre-registered study of wearable stress detection (Abu Owida et al., Sensors 2026;26:7340), which is cited; methods shared with that study are described in new words. All authors approved the submission. The authors have no competing interests. The study was funded by the Deanship of Scientific Research and Graduate Studies at King Khalid University (grant R.G.P.2/191/47); the funders had no role in the study. As a secondary analysis of public, de-identified data, it required no new ethical approval. The use of a large language model is reported in Methods (Section 2.6) and in detail in Online Resource 1 (Section S7), as the journal requires.

Thank you for considering our manuscript.

Yours sincerely,

Hamza Abu Owida (corresponding author), Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan; QQEMAIL_HAOQQ\
Abdulmohsen Algarni (corresponding author), Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia; QQEMAIL_AAQQ\
On behalf of all authors: Mohannad Banat, Hamza Abu Owida, Ayoub Alsarhan, Dimah Al-Fraihat and Abdulmohsen Algarni
