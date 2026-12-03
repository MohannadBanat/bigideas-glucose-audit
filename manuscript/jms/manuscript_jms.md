---
title: "Temporal Leakage Inflates Reported Accuracy of Wrist-Wearable Glucose Estimation: A Pre-Registered Re-Evaluation"
journal: "Journal of Medical Systems (Springer Nature), article type Research"
status: "JMS VERSION, 3 Dec 2026. Condensed from the JCM version of 24-25 Nov 2026 (manuscript/jcm/manuscript_jcm.md) to meet the JMS Research limit of 4,000 words of main text. No registered or exploratory number was changed; detail removed from the main text is in Online Resource 1. One post hoc, clearly labelled analysis was added (calibration, Online Resource 1, Table S3), because JMS requires calibration to be reported for AI/ML manuscripts; it is computed from the stored predictions of the registered run and changes no other number."
bibliography: references_jms.bib
csl: springer-basic-brackets.csl
---

<!--
Authoring rules (unchanged from the JCM version)
- Every number in the text and tables is copied from a file under results/ that a script wrote.
- The main text (Introduction to Conclusions) must stay at or under 4,000 words (JMS, Research).
- Citations use [@key]; keys are in references_jms.bib (a copy of references/references.bib with the
  Ramesh et al. preprint replaced by its published ISWC '26 version and the dataset typed as a dataset).
- E-mail addresses never appear in this public file; the build writes tokens that the private copy fills.
-->

**Mohannad Banat**^1^ · **Hamza Abu Owida**^1,\*^ · **Ayoub Alsarhan**^2^ · **Dimah Al-Fraihat**^3^ · **Abdulmohsen Algarni**^4,\*^

^1^ Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan

^2^ Department of Information Technology, Faculty of Prince Al-Hussein Bin Abdallah II for Information Technology, The Hashemite University, Zarqa 13133, Jordan

^3^ Department of Software Engineering, Faculty of Information Technology, Isra University, Amman 11622, Jordan

^4^ Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia

\* Corresponding authors: Hamza Abu Owida (QQEMAIL_HAOQQ); Abdulmohsen Algarni (QQEMAIL_AAQQ)

ORCID: Mohannad Banat 0009-0007-1413-4746; Hamza Abu Owida 0000-0001-6943-6134; Ayoub Alsarhan 0000-0001-9075-2828; Dimah Al-Fraihat 0000-0002-0993-8287; Abdulmohsen Algarni 0000-0002-7556-958X

**Acknowledgments** The authors thank the creators of the BIG IDEAs dataset for making it openly available. Funding: Deanship of Scientific Research and Graduate Studies, King Khalid University, grant R.G.P.2/191/47 (see Statements and Declarations).

## Abstract

The U.S. Food and Drug Administration has warned that unauthorised wearables
claiming to measure glucose without piercing the skin can lead to dangerous
errors in diabetes management. Published accuracy figures for wrist-worn
glucose estimation usually come from random splits of readings, which put the
same people and hours in training and test data. We tested whether such
figures reflect wrist-signal information. We re-evaluated glucose
estimation on the public BIG IDEAs dataset (Dexcom G6 continuous glucose
monitor and Empatica E4 wristband; 15 of 16 adults with high-normal glucose
or prediabetes analysed) under an analysis plan registered before modelling.
A re-implemented published model was compared with shortcut-only and constant
baselines under random-split and leave-one-participant-out evaluation. Under
the published random 80/20 split, our re-implementation reached R² = 0.61
(95% confidence interval 0.54–0.66; published 0.73). A model given only
participant identity and the time elapsed since the start of the recording
reached R² = 0.76 (0.72–0.80). Holding participants out reduced the
physiology model's R² to 0.07 (−0.06 to 0.16). Beyond time of day, meals, sex
and glycated haemoglobin, wrist physiology and activity improved the root
mean squared error by 0.39 mg/dL (−0.05 to 0.87). A constant prediction
placed 99.2% of readings in Clarke zones A and B, as did every model. On
these data, random-split accuracy reflects interpolation within each
recording, not wrist-signal information. Before clinicians or patients rely
on them, wearable glucose estimates should be validated on people the model
has not seen and compared against shortcut-only and constant baselines.

**Keywords** Continuous glucose monitoring · Wearable sensors · Machine learning · Data leakage · Model validation · Pre-registration

## 1 Introduction

Glucose values guide clinical decisions, from insulin dosing to the
recognition of dysglycaemia, so a device that reports glucose inaccurately is
a patient-safety problem. In February 2024, the U.S. Food and Drug
Administration (FDA) warned patients and health care providers not to use
smartwatches or smart rings that claim to measure blood glucose without
piercing the skin; it had authorised no such device, and inaccurate readings
can lead to errors in diabetes management [@fda_smartwatch_2024]. Accuracy
figures from research studies are part of the evidence that clinicians,
patients, developers and health systems use to judge whether non-invasive
estimation works. If those figures are inflated by the way models were
evaluated, they lend credibility to estimates that carry little information
about a person's glucose.

Wrist-worn devices that record heart rate, skin temperature, electrodermal
activity (EDA) and movement are cheaper and less invasive than continuous
glucose monitors (CGMs), and several studies have asked whether they can
stand in for a CGM in people with high-normal glucose or prediabetes
[@bent_digital_2021; @dunn_wearables_2021]. The public BIG IDEAs dataset made
this testable [@cho_bigideas_2026; @pollard_physionet_2026]. It pairs a
Dexcom G6 CGM with an Empatica E4 wristband and a food log for 16 adults over
8–10 days of ordinary life. Its authors evaluated a gradient-boosted model by
leave-one-person-out cross-validation (LOPO) and reported a root mean squared
error (RMSE) of 21.22 ± 4.14 mg/dL, with most feature importance from the
food log and user-entered variables [@bent_digital_2021]. A later study used
only passively recorded signals, circadian features and biological sex, and
reported R² = 0.73, an RMSE of 11.9 mg/dL and 99.4% of predictions in Clarke
zones A and B [@karunarathna_glucose_2025]. It evaluated models on "an 80/20
train–test split" of 26,380 five-minute epochs over 20 random seeds, did not
state whether participants were kept apart, and found biological sex to be
the most important feature.

The difference matters for deployment. A deployed model always meets a new
user, but a random split puts readings taken minutes apart from the same
person in training and test data. Record-wise splits are known to overstate
performance for new people [@saeb_usecase_2017; @little_cv_2017], leakage is
a common cause of irreproducible machine-learning results
[@kapoor_leakage_2023], and models can succeed through shortcuts correlated
with the target [@geirhos_shortcut_2020]. Ramesh et al. showed that
photoplethysmography-based glucose models that looked competitive under
random window-level splits failed when participants were held out
[@ramesh_reassessing_2026]. They did not study free-living multimodal wrist
data, controls for time or identity, or a registered plan. Our group
previously used a pre-registered design with shortcut controls to show that a
wearable stress detector raised alarms through most exercise sessions
[@abuowida_stress_2026].

This paper makes four contributions. (i) A participant-level re-evaluation
of glucose estimation on BIG IDEAs, with the analysis plan registered before
any model was trained. (ii) Shortcut-only controls (clock time, elapsed time
with identity, identity alone), which we found in no published work on this
dataset. (iii) A measure of what wrist physiology adds to time, meal and
demographic information for unseen participants. (iv) A data-quality check
showing that two participants' food logs do not line up with their CGM
recordings. We do not claim to be first to show that random splits inflate
wearable glucose estimates [@ramesh_reassessing_2026]; our contribution is to
identify what the inflated models use, under a registered plan, and to state
what this means for evaluating wearable estimates before they enter care.
Reporting follows TRIPOD+AI where its items apply [@collins_tripodai_2024]
(Online Resource 2).

## 2 Methods

The hypotheses, margins, exclusions, models and statistics were registered on
the Open Science Framework (OSF) on 22 November 2026
(https://doi.org/10.17605/OSF.IO/CVFA3) before any model was fitted to
glucose. The code that produced the results is byte-identical to the code
deposited with the registration (SHA-256 `dea04bc3…5333182b`). What the
authors had seen before registration is listed in Online Resource 1
(Section S1); deviations and clarifications are in Online Resource 1 (Table S1).

### 2.1 Dataset and data-quality checks

We used version 1.1.3 of the BIG IDEAs Lab Glycemic Variability and Wearable
Device Data [@cho_bigideas_2026] on PhysioNet [@pollard_physionet_2026]
(Open Data Commons Attribution licence). Sixteen adults aged 35–65 years
with high-normal glucose or prediabetes (9 female, 7 male; HbA1c 5.3–6.4%)
wore the CGM (interstitial glucose every 5 min) and the E4 (blood volume
pulse, EDA, skin temperature, three-axis acceleration and device-derived
heart rate and inter-beat intervals) for 8–10 days and logged food
[@bent_digital_2021]. The sample size was fixed by the dataset; instead of a
sample size calculation, the registration fixed the smallest differences
treated as meaningful (Section 2.5).

Meal features are valid only if the food log and CGM share a clock. Before
registration we tested, per participant, whether logged meals were followed
by a rise in glucose, against random times and against time-shifted meal
logs (Online Resource 1, Section S2). Fourteen participants passed
(Fig. 1): their mean meal rise was 28.8–47.1 mg/dL against 11.8–22.3 mg/dL
at random times, and the best shift lay between −30 and +15 min. For
participant 015, the food log covers 5–13 July (shifted dates) and the CGM
19–27 July. For participant 016, the rise at logged meals (19.6 mg/dL) did
not differ from that at random times (19.1 mg/dL; p = 0.45). Meal features
were therefore registered for the 14 aligned participants only.

![**Fig. 1** Mean glucose rise in the 2 h after logged meals, recomputed after shifting all logged meal times of a participant by −12 to +12 h (one panel per participant). The dashed line is the same statistic at random times in the same recording. For aligned participants the curve peaks at a shift near zero. For 015, no logged meal falls inside the CGM recording. For 016, there is no peak at zero](../../results/time_of_day/fig_lag_sweep_minutes.png){width=15.5cm}


We excluded the first 2 h of each CGM record and after any gap longer than
2 h, and any reading for which more than half of the expected E4 samples of
any signal were missing in the preceding 5 min, following Karunarathna and
Liang [@karunarathna_glucose_2025]. A participant was excluded if fewer than
864 readings (72 h) had both CGM and usable E4 data. This data-integrity
rule depends only on device recording times. Only participant 015 failed it
(470 usable readings; next lowest 1331); a pre-specified sensitivity
analysis (EA6) repeats every registered test with 015 included. Feature
validity rules and training-fold median imputation are described in Online
Resource 1 (Section S3).

### 2.2 Features and models

All window features use the 5 min before each CGM reading (full definitions
in Online Resource 1, Section S4). Physiology (PHYS; 19 features) covers
tonic and phasic EDA, pulse rate and variability from inter-beat intervals,
heart rate and skin temperature. Activity (ACT; 5) summarises acceleration
magnitude over 5 min and 2 h. Clock time (TIME; 3) is minutes from midnight
and its sine and cosine. Elapsed time (ELAPSED; 1), minutes since the
participant's first CGM reading, has no physiological meaning and was
registered only as a leakage probe. Meals (MEAL; 7) are time since the last
meal and carbohydrate and sugar over the previous 2, 8 and 24 h. Identity
(ID) is sex and HbA1c; in random-split experiments only, ID+P adds a one-hot
participant indicator. FULL-KL approximates the published model
[@karunarathna_glucose_2025] (PHYS, ACT, TIME and sex, with its top-30
random-forest feature selection; our 28 candidates were all kept, as
registered); its code is not public, so we replaced its physiology features
with ours. FULL-B approximates the input domains of Bent et al.
[@bent_digital_2021] (PHYS, ACT, TIME, MEAL, sex and HbA1c).

The primary model was XGBoost [@chen_xgboost_2016] and the secondary model
ridge regression, each in a pipeline of median imputation, standard scaling
and the regressor fitted on training data only, with hyperparameters tuned
by five-fold inner cross-validation (Online Resource 1, Table S2). The reference
baseline predicts the training-fold mean.

### 2.3 Evaluation schemes

RANDOM pooled all readings and split them 80/20 at random, as published
[@karunarathna_glucose_2025], with 20 seeds. LOPO held out each participant
once (15 folds; 14 with MEAL features). BLOCKED-*b* cut each recording into
five contiguous blocks, held out each block once and removed training
readings within *b* minutes of it (*b* ∈ {0, 30, 60, 120, 240}).

### 2.4 Registered experiments and hypotheses

Six experiments and eight hypotheses were registered (Table 1); H1, H2b and
H4 were primary. H2, H2b and H3 compare shortcut models with FULL-KL and pass
trivially if FULL-KL learns nothing, so they were to be interpreted only if
the lower 95% bound of the E1 R² exceeded 0.30.

**Table 1** Registered experiments and hypotheses

| Exp. | Question | Comparison | Hypothesis |
|----|------------|----------|------------|
| E1 | Does the re-implementation reach the published R²? | FULL-KL, RANDOM | Descriptive. Approximately reproduced if mean R² ≥ 0.63 |
| E2 | How much does holding participants out cost? | FULL-KL, RANDOM vs LOPO | H1: R² drop > 0.30 |
| E3 | Do shortcuts alone match the full model under RANDOM? | TIME+ID+P, ELAPSED+ID+P, ID+P vs FULL-KL | H2, H2b: non-inferior within 0.05 R². H3: ID+P R² > half of FULL-KL R² |
| E4 | What does wrist physiology add under LOPO? | Mean baseline; TIME+MEAL+ID; FULL-B (14 participants) | H4: RMSE gain from adding PHYS+ACT < 2.0 mg/dL. H5: FULL-B R² exceeds the baseline by < 0.10 |
| E5 | Does the Clarke grid separate models from a constant? | Mean baseline under LOPO | H6: zones A+B ≥ 90% |
| E6 | Do neighbouring readings leak? | BLOCKED-0 vs BLOCKED-60 | H7: R² falls with a 60-min buffer |

### 2.5 Metrics and statistical analysis

We report R², RMSE, mean absolute relative difference (MARD) and Clarke
error-grid zones [@clarke_ceg_1987], pooled over test readings and per
participant. Uncertainty was estimated with a participant-level bootstrap
(10,000 resamples) [@efron_bootstrap_1993]; in RANDOM, a participant's
predictions were pooled over seeds, and both arms of a comparison were
recomputed within each resample. Because intervals are wide with 15
participants [@varoquaux_cvfailure_2018], non-inferiority margins were fixed
in advance. The eight tests were one-sided with Holm–Bonferroni correction
at a family-wise α of 0.05 [@holm_1979]. Exploratory analyses EA1–EA5 are
uncorrected and carry no verdicts. Calibration (intercept and slope of
observed on predicted glucose) was not registered; it was added after the
results, at the journal's request, and is reported in Online Resource 1
(Table S3).

### 2.6 Implementation, reporting and use of generative AI

Analyses ran in Python 3.13.18 with pandas 3.0.5, NumPy 2.5.3, SciPy 1.18.1,
scikit-learn 1.9.1, XGBoost 3.4.1 and Matplotlib 3.11.2. Code, registration,
check outputs and every reported number are on GitHub
(https://github.com/MohannadBanat/bigideas-glucose-audit) and archived on
Zenodo (https://doi.org/10.5281/zenodo.24448197). A model card and dataset
datasheet are in Online Resource 1 (Section S6). No patients or members of
the public were involved. A large language model, Claude Opus 5.5
(Anthropic), was used between 22 November and 3 December 2026 through
Anthropic's Claude applications (agentic chat interface with code
execution, default settings) to write the analysis code, draft the text,
and check the code, numbers and references; representative instructions are
listed in Online Resource 1 (Section S7). Every number in the text was
checked by script against the files written by the analysis code, every
reference was checked against Crossref or the publisher's record, and the
authors reviewed the registration, code, outputs and text and take full
responsibility for them.

## 3 Results

Intervals are two-sided 95% participant-bootstrap intervals; *p* values are
one-sided and Holm-corrected (smallest attainable 0.0008).

### 3.1 Cohort

The 16 recordings held 36,898 CGM readings; 36,266 remained after removing
warm-up and 28,404 had usable E4 data (Online Resource 1, Table S4). Readings
without E4 data came from periods when the band was not worn. The registered
analyses used 27,934 readings from 15 participants (median 159 h of usable
data; range 111–196 h), and 26,135 readings from 14 participants with MEAL
features. Glucose was 114.7 ± 22.9 mg/dL (mean ± SD); 0.6% of readings were
below 70 mg/dL and 1.5% above 180 mg/dL. EDA features were valid in a median
of 98% of readings per participant (range 71–100%), pulse-rate and
heart-rate-variability features in only 28% (range 15–52%).

### 3.2 Random split and leave-one-participant-out

Under the published random split, FULL-KL reached a mean R² of 0.613 over 20
seeds (SD 0.014). Pooled, R² was 0.612 (0.539–0.664), RMSE 14.3 mg/dL
(13.0–15.9) and Clarke A + B 99.4% (Table 2; Fig. 2), against published
values of 0.73, 11.9 mg/dL and 99.4% [@karunarathna_glucose_2025]. The mean
R² was below the registered 0.63, so the published R² was *not*
approximately reproduced. Its lower bound (0.550) exceeded the guard of
0.30, so H2, H2b and H3 are interpretable.

**Table 2** Pooled performance of every registered configuration (95% CI)

| Exp. | Inputs | Evaluation | R² | RMSE (mg/dL) | MARD (%) | Zone A (%) | Zones A+B (%) |
|----|---------------|-----------|--------------|------------|------|------|------|
| E1 | FULL-KL | RANDOM | 0.612 (0.539–0.664) | 14.3 (13.0–15.9) | 8.9 | 90.7 | 99.4 |
| E3 | TIME+ID+P | RANDOM | 0.359 (0.259–0.434) | 18.4 (16.6–20.4) | 11.6 | 83.2 | 99.3 |
| E3 | ELAPSED+ID+P | RANDOM | 0.763 (0.717–0.797) | 11.2 (10.3–12.0) | 6.8 | 95.3 | 99.6 |
| E3 | ID+P | RANDOM | 0.188 (0.081–0.279) | 20.7 (18.6–22.8) | 13.2 | 77.6 | 99.2 |
| E2 | FULL-KL | LOPO | 0.071 (−0.062 to 0.156) | 22.1 (19.7–24.3) | 14.3 | 74.9 | 99.2 |
| E2 | FULL-KL (ridge) | LOPO | 0.059 (−0.079 to 0.154) | 22.2 (19.8–24.5) | 14.4 | 74.4 | 99.2 |
| E5 | Training mean | LOPO | −0.030 (−0.109 to −0.017) | 23.3 (21.0–25.4) | 15.5 | 70.4 | 99.2 |
| E4 | Training mean | LOPO (14) | −0.033 (−0.116 to −0.018) | 23.5 (21.2–25.7) | 15.6 | 69.8 | 99.2 |
| E4 | TIME+MEAL+ID | LOPO (14) | 0.177 (0.082–0.243) | 21.0 (18.7–23.1) | 13.9 | 76.3 | 99.2 |
| E4 | FULL-B | LOPO (14) | 0.208 (0.099–0.279) | 20.6 (18.1–22.9) | 13.4 | 77.9 | 99.2 |
| E4 | FULL-B (ridge) | LOPO (14) | 0.154 (−0.031 to 0.277) | 21.3 (18.5–23.9) | 13.7 | 76.8 | 99.2 |
| E6 | FULL-KL without sex | BLOCKED-0 | 0.112 (0.032–0.163) | 21.6 (19.4–23.7) | 14.0 | 76.2 | 99.2 |
| E6 | FULL-KL without sex | BLOCKED-30 | 0.108 (0.026–0.159) | 21.6 (19.5–23.7) | 14.0 | 76.1 | 99.2 |
| E6 | FULL-KL without sex | BLOCKED-60 | 0.108 (0.027–0.158) | 21.6 (19.5–23.7) | 14.0 | 76.2 | 99.2 |
| E6 | FULL-KL without sex | BLOCKED-120 | 0.106 (0.025–0.156) | 21.7 (19.5–23.7) | 14.0 | 76.1 | 99.2 |
| E6 | FULL-KL without sex | BLOCKED-240 | 0.106 (0.025–0.158) | 21.7 (19.5–23.7) | 14.0 | 76.3 | 99.2 |

LOPO, leave-one-participant-out; (14), the 14 participants with aligned food logs; MARD, mean absolute relative difference; RMSE, root mean squared error

![**Fig. 2** R² of every registered configuration. Orange: random 80/20 split of readings (E1, E3). Blue: participant held out (E2, E4, E5). "(14)": the 14 participants with aligned food logs. Points are pooled over all test readings; bars are 95% participant-bootstrap intervals](../../results/experiments/figures/fig2_random_vs_lopo.png){width=15.5cm}


Holding participants out reduced the FULL-KL R² to 0.071 (−0.062 to 0.156)
and raised the RMSE to 22.1 mg/dL (19.7–24.3). The drop of 0.542
(0.465–0.647) exceeded the registered margin of 0.30 (Holm *p* = 0.0008):
**H1 was supported** (Table 3). Ridge regression agreed (LOPO R² 0.059).
FULL-KL had a lower RMSE than the training-mean baseline for 11 of 15
participants, but its R² around each participant's own mean was negative for
9 of 15 (Fig. 3). The LOPO RMSE is close to the 21.2 ± 4.1 mg/dL of Bent et
al. [@bent_digital_2021].

**Table 3** Registered tests (primary analysis, 15 participants; 14 for H4 and H5)

| Test | Registered claim | Estimate (95% CI) | Holm *p* | Result |
|--------|---------------|-------------|-----|--------|
| H1 (primary) | R²(RANDOM) − R²(LOPO) > 0.30 | 0.542 (0.465–0.647) | 0.0008 | Supported |
| H2 | R²(FULL-KL) − R²(TIME+ID+P) < 0.05, RANDOM | 0.254 (0.220–0.298) | 1.0 | Not established |
| H2b (primary) | R²(FULL-KL) − R²(ELAPSED+ID+P) < 0.05, RANDOM | −0.151 (−0.203 to −0.112) | 0.0008 | Supported |
| H3 | R²(ID+P) − 0.5 R²(FULL-KL) > 0 | −0.118 (−0.205 to −0.043) | 1.0 | Not supported |
| H4 (primary) | RMSE(TIME+MEAL+ID) − RMSE(FULL-B) < 2.0 mg/dL | 0.39 (−0.05 to 0.87) | 0.0008 | Supported |
| H5 | R²(FULL-B) − R²(mean) < 0.10 | 0.240 (0.144–0.355) | 1.0 | Not supported |
| H6 | Clarke A+B of mean baseline ≥ 90% | 99.2 (98.3–99.9) | 0.0008 | Supported |
| H7 | R²(BLOCKED-0) − R²(BLOCKED-60) > 0 | 0.0043 (0.0009–0.0081) | 0.028 | Supported |

![**Fig. 3** RMSE for each held-out participant under LOPO. Each marker is one participant; the bar is the median. The two right-hand columns use the 14 participants with aligned food logs](../../results/experiments/figures/fig3_per_participant.png){width=15.5cm}


### 3.3 Shortcut-only models

A model that knew only the participant, their sex and HbA1c, and the minutes
since their first CGM reading (ELAPSED+ID+P) reached R² = 0.763
(0.717–0.797) and RMSE = 11.2 mg/dL (10.3–12.0) under the random split,
exceeding FULL-KL by 0.151 (0.112–0.203) and the published RMSE of
11.9 mg/dL: **H2b was supported** (Holm *p* = 0.0008). With clock time in
place of elapsed time (TIME+ID+P), R² was 0.359 (0.259–0.434), 0.254
(0.220–0.298) below FULL-KL, so **non-inferiority was not established for
H2** (Holm *p* = 1.0). Identity alone (ID+P) reached R² = 0.188
(0.081–0.279), less than half of FULL-KL (difference −0.118, −0.205 to
−0.043): **H3 was not supported** (Holm *p* = 1.0). The leakage therefore
comes from where in a recording a reading lies, not from time of day or
identity alone.

### 3.4 What wrist physiology adds

In the 14 participants with aligned food logs, held out one at a time, the
training-mean baseline had R² = −0.033 (−0.116 to −0.018) and RMSE =
23.5 mg/dL. Time, meals, sex and HbA1c (TIME+MEAL+ID) reached R² = 0.177
(0.082–0.243) and RMSE = 21.0 mg/dL (18.7–23.1); adding physiology and
activity (FULL-B) gave R² = 0.208 (0.099–0.279) and RMSE = 20.6 mg/dL
(18.1–22.9). The RMSE gain of 0.39 mg/dL (−0.05 to 0.87) lay below the
registered 2.0 mg/dL margin (Holm *p* = 0.0008): **H4 was supported**.
FULL-B exceeded the baseline R² by 0.240 (0.144–0.355), more than the 0.10
margin, so **H5 was not supported** (Holm *p* = 1.0); TIME+MEAL+ID alone
exceeded the baseline by 0.210 (point estimates).

### 3.5 Clarke grid and temporal leakage

A constant prediction placed 99.2% (98.3–99.9) of held-out readings in Clarke
zones A + B (Fig. 4): **H6 was supported** (Holm *p* = 0.0008). Every
configuration, from the constant to ELAPSED+ID+P, placed 99.2–99.6% in zones
A + B (Table 2); zone A ranged from 70.4% (constant, LOPO) to 95.3%
(ELAPSED+ID+P, random split).

![**Fig. 4** Clarke error grids for the training-mean baseline and FULL-KL, both under LOPO (15 participants). The two place the same share of readings in zones A + B](../../results/experiments/figures/fig4_clarke.png){width=15.5cm}


With contiguous blocks and no buffer (BLOCKED-0), FULL-KL inputs without sex
reached R² = 0.112 (0.032–0.163), against 0.108 (0.027–0.158) with a 60-min
buffer. The difference of 0.0043 (0.0009–0.0081) was above zero (Holm
*p* = 0.028): **H7 was supported**, but it is about one hundredth of the
random-versus-LOPO drop, and longer buffers changed R² by less than 0.01
(Fig. 5). Fig. 6 summarises all eight tests.

![**Fig. 5** R² of FULL-KL inputs (without sex) under BLOCKED evaluation, against the buffer removed between training and test blocks (95% participant-bootstrap intervals)](../../results/experiments/figures/fig5_buffer.png){width=15.5cm}


![**Fig. 6** The eight registered tests. Each panel shows the estimate and its two-sided 95% participant-bootstrap interval; the dashed orange line is the registered margin. Blue: supported after Holm correction; grey: not supported or not established](../../results/experiments/figures/fig6_hypotheses.png){width=15.5cm}


### 3.6 Sensitivity, exploratory and calibration analyses

With participant 015 included (EA6), every verdict was unchanged except H7
(difference 0.0021, −0.0016 to 0.0062; Holm *p* = 0.58); all other estimates
moved by less than 0.01 in R² (Table 4). In exploratory analyses (Online
Resource 1, Section S5), FULL-KL without sex reached a LOPO R² of −0.011
(−0.099 to 0.040) (EA5). Personalised models trained on the first half of
each recording did no better than that participant's first-half mean (R²
0.141 vs 0.142; EA2). Under a simple CGM-error model, a perfect estimator of
blood glucose would reach R² ≈ 0.59 against the CGM (EA3). Without meal
features, physiology and activity improved RMSE by 1.02 mg/dL (0.26–2.01)
(EA4). Sex had the largest SHAP attribution under both schemes (EA1). Post
hoc, random-split models had calibration slopes above 1 (FULL-KL 1.18,
1.13–1.23) and the LOPO FULL-KL slope was 0.78 (0.34–1.20) (Online
Resource 1, Table S3).

**Table 4** Registered tests in the primary analysis and in the pre-specified sensitivity analysis EA6 (participant 015 included)

| Test | Primary: estimate (95% CI) | Primary Holm *p* | EA6: estimate (95% CI) | EA6 Holm *p* | Verdict changes? |
|---|--------|----|--------|----|-----|
| H1 | 0.542 (0.465–0.647) | 0.0008 | 0.539 (0.464–0.642) | 0.0008 | No |
| H2 | 0.254 (0.220–0.298) | 1.0 | 0.256 (0.222–0.299) | 1.0 | No |
| H2b | −0.151 (−0.203 to −0.112) | 0.0008 | −0.152 (−0.203 to −0.113) | 0.0008 | No |
| H3 | −0.118 (−0.205 to −0.043) | 1.0 | −0.119 (−0.206 to −0.046) | 1.0 | No |
| H4 | 0.39 (−0.05 to 0.87) | 0.0008 | 0.39 (−0.05 to 0.87) | 0.0008 | No |
| H5 | 0.240 (0.144–0.355) | 1.0 | 0.240 (0.144–0.355) | 1.0 | No |
| H6 | 99.2 (98.3–99.9) | 0.0008 | 99.2 (98.3–99.9) | 0.0008 | No |
| H7 | 0.0043 (0.0009–0.0081) | 0.028 | 0.0021 (−0.0016 to 0.0062) | 0.578 | Yes |

## 4 Discussion

### 4.1 What a random-split R² measures

Under the random split used in the published work, a model that knew only
which participant a reading came from and how many minutes had passed since
the start of the recording estimated glucose better than our
re-implementation of the published physiology model (R² 0.76 against 0.61).
CGM glucose changes slowly relative to 5-min sampling, so under a random
split nearly every test reading has training neighbours from the same person
minutes away, and a flexible model can interpolate. Clock time with identity
(H2) reached only about half of the FULL-KL R², and identity alone (H3) less
than half, so the shortcut is neither a shared daily rhythm nor each person's
mean: it is the position of a reading within a recording. Contiguous blocks
removed almost all of it (R² 0.11, near the LOPO value), although training
data still held the same participant's other days.

Our re-implementation did not reach the published R², and it used different
physiology features, so our results do not show what the published model
learned. They show that, on the same data and split, an R² of this size is
reached more easily with no physiology at all, and that the same physiology
explains almost none of the variance in an unseen person. Under a simple
error model, the random-split R² values also reach or exceed the ceiling set
by CGM error (EA3), which suggests these models partly learn the CGM's own
temporally correlated error. A random-split R² on these data cannot be read
as evidence that wrist signals carry information about glucose.

### 4.2 What wrist physiology adds

Held out by participant, the best model (FULL-B) explained about a fifth of
the variance (R² 0.21; RMSE 20.6 mg/dL), mostly from time of day, meals and
HbA1c; removing the wristband signals cost 0.4 mg/dL of RMSE, a fifth of the
registered margin (H4). This agrees with Bent et al., whose food-log and
demographic variables carried most importance [@bent_digital_2021]. Without
sex, FULL-KL explained nothing for unseen people (EA5), personalised models
matched the person's mean (EA2), and without meal logs the wrist signals
recovered about 1 mg/dL (EA4). H5 failed because time, meals and HbA1c, not
physiology, lifted FULL-B above the baseline; it is not evidence for the
wristband.

### 4.3 Why the Clarke grid is not evidence of accuracy

The Clarke grid judges whether glucose readings would lead to wrong
treatment in diabetes [@clarke_ceg_1987]. In BIG IDEAs, 98% of readings lie
between 70 and 180 mg/dL, where zone B is wide and zones C and E cannot be
reached by a prediction near the cohort mean, so a constant scored 99.2% in
zones A + B, like every model; Ramesh et al. reported the same for
photoplethysmography [@ramesh_reassessing_2026]. Later grids grade risk more
finely [@parkes_consensus_2000; @klonoff_seg_2014], but no error grid
replaces comparison with a constant baseline evaluated on unseen
participants.

### 4.4 Implications for evaluating wearable estimates

For a clinician, patient or health system, the question is whether a
wristband estimate says more about a person's glucose than knowing nothing
about them. Here it barely did: held out by participant, the physiology
model had an RMSE of 22.1 mg/dL against 23.3 mg/dL for the training mean,
with a glucose SD of 22.9 mg/dL, and zone A rose only from 70.4% to 74.9%.
Under a random split, the same kind of model looked accurate (RMSE
14.3 mg/dL; 99.4% in zones A + B), and a model without physiology looked
better still. These are the figures that reach readers, regulators and
product teams. Because only 0.6% of readings were below 70 mg/dL, neither
this study nor the work it re-evaluates can show whether wrist signals
detect hypoglycaemia.

For anyone validating or procuring wearable glucose estimation, our results
support five practices: (1) evaluate on participants the model has not seen,
or on contiguous blocks when within-person accuracy is the goal; (2) report
shortcut-only baselines (training mean, identity, clock time and, under
within-person splits, elapsed time) evaluated the same way; (3) report R²,
RMSE and MARD beside those baselines, and not the Clarke A + B percentage in
normoglycaemic cohorts; (4) check that food logs and CGM share a clock
before using meal features; and (5) register the analysis plan, with margins
for a useful improvement, before training models.

### 4.5 Limitations

The cohort is small (15 participants), so intervals are wide; the registered
margins keep conclusions from resting on non-significant differences.
Participants had high-normal glucose or prediabetes and wore one device
model, so results may not transfer to people with diabetes or other
wearables, and hypoglycaemia could not be assessed. The CGM is itself a
noisy reference (MARD 10.0% against blood glucose [@wadwa_g6_2018]). FULL-KL
is an approximate re-implementation, so our conclusions concern the
evaluation design, not the exact published model. Pulse features were valid
in about a quarter of readings, and imputation may have weakened them. Meal
features were unavailable for two participants. H7 was negligible in size
and not supported with 015 included, so we draw no conclusion from it.
Calibration was assessed post hoc. Finally, the design follows our earlier
stress-detection study [@abuowida_stress_2026]; the shortcut-only controls
and constant baseline were registered so that conclusions rest on direct
comparisons rather than on that expectation.

## 5 Conclusions

On the BIG IDEAs dataset, the accuracy of wrist-wearable glucose estimation
under a random split of readings is explained by where each reading lies in a
participant's recording: a model with no physiology outperformed the
physiology model. Held out by participant, wrist physiology explained almost
none of the variance in glucose and improved RMSE by only 0.4 mg/dL beyond
what time, meals, sex and HbA1c already provided, and a constant prediction
placed 99.2% of readings in Clarke zones A + B. Claims that wrist wearables
estimate glucose should rest on participant-held-out evaluation against
shortcut-only and constant baselines. Without such evidence, wrist-wearable
glucose estimates should not be relied on for clinical decisions.

<!-- END MAIN TEXT -->

## Supplementary Information

The online version contains supplementary material. Online Resource 1 (ESM_1.pdf): supplementary methods and results (deviations from the registration, model settings, information seen before registration, alignment check, pre-processing and feature definitions, per-participant cohort table, exploratory analyses EA1–EA5, post hoc calibration, model card and dataset datasheet, use of generative AI). Online Resource 2 (ESM_2.pdf): completed TRIPOD+AI checklist.

## Statements and Declarations

**Funding** This research was financially supported by the Deanship of Scientific Research and Graduate Studies at King Khalid University under research grant number (R.G.P.2/191/47). The funders had no role in the design of the study; in the collection, analyses, or interpretation of data; in the writing of the manuscript; or in the decision to publish the results.

**Competing interests** The authors have no competing interests to declare that are relevant to the content of this article.

**Ethics approval** Not applicable. This study is a secondary analysis of a publicly available, de-identified dataset (PhysioNet, Open Data Commons Attribution licence) and involved no contact with participants. The original data collection was approved by the institutional review board of the dataset authors [@bent_digital_2021].

**Consent to participate** Not applicable to the present secondary analysis of de-identified public data. Informed consent was obtained by the original investigators [@bent_digital_2021].

**Consent to publish** Not applicable. The article contains no individual person's identifiable data.

**Data availability** The dataset is openly available on PhysioNet at https://doi.org/10.13026/aw6y-fc44 (version 1.1.3). The registered analysis plan is at https://doi.org/10.17605/OSF.IO/CVFA3. All derived outputs (feature tables, predictions, metrics and test results) are archived on Zenodo at https://doi.org/10.5281/zenodo.24448197.

**Code availability** The analysis code is available at https://github.com/MohannadBanat/bigideas-glucose-audit (MIT licence); the version used for this article is archived on Zenodo at https://doi.org/10.5281/zenodo.24448197.

**Author contributions** Conceptualization: Mohannad Banat, Hamza Abu Owida; Methodology: Mohannad Banat; Software: Mohannad Banat; Validation: Mohannad Banat; Formal analysis: Mohannad Banat; Investigation: Mohannad Banat; Data curation: Mohannad Banat; Writing – original draft: Mohannad Banat; Writing – review and editing: Mohannad Banat, Hamza Abu Owida, Ayoub Alsarhan, Dimah Al-Fraihat, Abdulmohsen Algarni; Visualization: Mohannad Banat; Supervision: Hamza Abu Owida; Project administration: Mohannad Banat; Funding acquisition: Abdulmohsen Algarni. All authors read and approved the final manuscript.

## References

::: {#refs}
:::
