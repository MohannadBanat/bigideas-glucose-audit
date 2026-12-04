---
title: "S1 Appendix. Supplementary methods and results"
bibliography: references_plosdh.bib
csl: plos.csl
---

Supporting information for: Temporal leakage inflates reported accuracy of wrist-wearable glucose estimation: A pre-registered re-evaluation

Mohannad Banat, Hamza Abu Owida, Ayoub Alsarhan, Dimah Al-Fraihat, Abdulmohsen Algarni

Corresponding authors: Hamza Abu Owida, Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan (QQEMAIL_HAOQQ); Abdulmohsen Algarni, Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia (QQEMAIL_AAQQ)

Supplementary methods and results. Every number is copied from a file under `results/` in the archived code (https://doi.org/10.5281/zenodo.24448197), except Table D, which was computed after the registered run (see Section S5).

## Deviations from the registration and model settings

**Table A. Deviations from, and clarifications of, the registered plan.**

| Item | Registered text | What was done | Reason | Effect on registered tests |
|---|---|---|---|---|
| Number of LOPO folds and participant indicators | §6: "16 folds (14 for MEAL sets)"; §4: ID+P "2 (+16)" | 15 folds and 15 indicators | The same registration excludes participant 015 by rule 7 (§3), which leaves 15; the OSF form states 15. The two numbers were not updated when rule 7 was added | None: the code was registered with rule 7 in place |
| E1 decision rule | "mean R² at least 0.63" | Mean of the 20 per-seed R² values (0.613); the pooled R² (0.612) is also reported | The registration does not say which mean; both are below 0.63 | None |
| FULL-KL feature selection | Top 30 by random-forest importance "(or all, if fewer)" | All 28 candidate features kept in every fold | 28 < 30, as registered | None |
| Exploratory analyses EA1–EA5 | One-line descriptions (§9) | Details fixed in `code/exploratory.py`, committed (0865e8c) after the registered run had started and before any registered result existed | §9 leaves details open (e.g., the SHAP split for EA1, the inner CV for EA2) | None: exploratory analyses are outside the Holm family |
| Inner CV in the manuscript draft | §5: ungrouped for E1 and E3 | Ungrouped for E1 and E3, as registered | The pre-results draft of the methods named only E1; corrected to match the registration and the code | None |
| Calibration (added post hoc) | Not registered | Calibration intercept and slope computed post hoc from the stored predictions (Table D; `code/calibration_posthoc.py`) | TRIPOD+AI asks for calibration to be reported | None: no registered test uses it |

No registered hypothesis, margin, model, grid, metric, exclusion rule or
statistical procedure was changed.

**Table B. Model settings, as registered.**

| Setting | Value |
|-----|-----------|
| XGBoost grid | Depth ∈ {3, 6}; trees ∈ {100, 300}; learning rate ∈ {0.05, 0.1}; subsampling 0.8 |
| Ridge grid | α ∈ {0.1, 1, 10, 100} |
| Pipeline | Median imputation, standard scaling, regressor; fitted on training data only |
| Inner CV | Five-fold; grouped by participant for E2, E4, E5 and E6; ungrouped for E1 and E3 |
| Feature selection (FULL-KL) | Random-forest importance on the training data; top 30 features |
| Seeds | 0–19 for random splits; one fit per fold for LOPO and BLOCKED |
| Bootstrap | 10,000 participant resamples (seed 20261122) |

CV, cross-validation; LOPO, leave-one-participant-out.

## S1 Information seen before registration

Before registration, the authors had read the dataset documentation and the
published articles. They had also run the alignment check of Section S2,
which read the food logs, CGM values and `Demographics.csv` but no E4 data,
and had built the feature table, which computes model inputs but fits no
model. From the feature build they had seen, per participant, how many
readings fell in the sensor warm-up, lacked E4 data, or remained usable;
these counts led to the data-integrity rule of Section S3. The glucose
values in the feature table were not summarised, and the analysis code was
tested only on a synthetic noise target. One rule of the alignment check was changed after its first run.
The day-shift comparison originally included shifts that kept as few as 5
meal events, and noise in those shifts flagged three participants who were
otherwise aligned. The change is documented with the check's code and
output.

## S2 Food-log and CGM alignment check

Meal-based features are valid only if the food log and the CGM share a
clock. Before registration we therefore tested, for each participant,
whether logged meals are followed by a rise in glucose. Food entries
within 30 min of each other were merged into one meal event, and events
with less than 10 g of carbohydrate were ignored. For each event we
computed the *meal rise*: the highest glucose value in the 2 h after the
logged time minus the mean glucose in the 15 min before it. A participant
passed if four conditions held. (a) At least 80% of meal events fell inside
the CGM recording. (b) The mean meal rise exceeded that at random times in
the same recording (2000 permutations, p < 0.05). (c) Shifting all meal
times by whole days (−21 to +21 days) did not give a larger mean rise than
a shift of zero. Only shifts that kept at least half the events were
compared. (d) The best shift within ±12 h was within 60 min of zero.

Fourteen participants passed (main text, Fig 1; whole-day shifts in Fig A). For them, the mean meal rise was
28.8–47.1 mg/dL, against 11.8–22.3 mg/dL at random times, and the best
shift lay between −30 and +15 min. Two participants failed. For participant
015, the food log covers 5–13 July (shifted dates) while the CGM covers
19–27 July, so no logged meal falls inside the recording. For participant
016, the rise at logged meals (19.6 mg/dL) did not differ from that at
random times (19.1 mg/dL; p = 0.45). Its largest rise came from a shift of
−3 h, but the offset could not be confirmed, so it was not corrected.
Meal-based features were therefore registered for the 14 aligned
participants only (Section S4).

The same check, run on the version 1.1.2 food logs of the four participants
whose logs changed in version 1.1.3, explains the problem. In version
1.1.2, none of these four logs overlapped its CGM recording: each began
about 5 months before the CGM data. Their version 1.1.1 files are
byte-identical to version 1.1.2. Version 1.1.3 fully realigned 007 and 013.
It moved 016 into the recording window, but with no detectable meal
response, and it left 015 outside the window
(`results/food_log_versions/`). Miyakoshi and Ito related postprandial
glucose to logged nutrients using version 1.1.1 [@miyakoshi_glucose_2024].
For four of the 16 participants, that version's food logs did not overlap
the CGM data at all.

Clock time itself appears preserved by the date shift. In 15 of 16 participants, the first food entry of the day falls
between 05:00 and 11:00 (median per participant). The exception,
participant 010, logs the same breakfast at about 04:30 on six days, and
the CGM confirms meals at those times.

![**Fig A.** Mean glucose rise in the 2 h after logged meals after shifting all logged meal times of a participant by whole days (−21 to +21 days; one panel per participant). Faint segments are shifts that keep fewer than half of the meal events, which the check did not use. For aligned participants the largest rise is at a shift of zero](../../results/time_of_day/fig_lag_sweep_days.png)

## S3 Pre-processing, exclusions and feature validity

Each CGM reading is one sample, and its value in mg/dL is the target. CGM
values from earlier times were never used as inputs, which keeps the task
one of estimation rather than forecasting. We excluded the first 2 h of
each CGM record, and the first 2 h after any gap longer than 2 h, to remove
sensor warm-up. Following Karunarathna and Liang
[@karunarathna_glucose_2025], a reading was excluded if, in the 5 min before
it, more than half of the expected samples were missing for any of the
ACC, BVP, EDA, skin-temperature or HR signals.

One data-integrity rule applied at the level of participants. A participant
was excluded from all registered experiments if fewer than 864 readings
(72 h at 5-min sampling) had both a CGM value and usable E4 data after the
two rules above. The rule depends only on when the two devices were
recording, not on glucose values or model performance. It guarantees at
least three full daily cycles per participant, and enough training data
around each test block in the BLOCKED-240 scheme, which removes up to 8 h
around every test block. Only participant 015 failed it: 470 usable readings
(about 39 h), because its E4 recording started two weeks before its CGM
recording and ended two days before it. The next-lowest participant had
1331 usable readings. The threshold was set before registration but after
the per-participant reading counts had been seen (Section S1). A
pre-specified sensitivity analysis repeats every registered test with 015
included (EA6; main text, Section 3.6 and Table 4). The main analyses therefore use 15 participants,
and 14 when MEAL features are used, since 015 also failed the alignment
check.

Validity rules for individual features were fixed in the registration.
Values that broke a rule were set to missing, and the reading was kept.

- EDA features required more than half of the window's samples to be at
  least 0.05 µS.
- Skin-temperature features required more than half of the samples to lie
  between 20 and 40 °C.
- Pulse-rate features required inter-beat intervals covering at least half
  of the window. Heart-rate-variability features required at least 70%.

Missing values were imputed with the median of the training fold inside the
model pipeline. Table C gives the number of readings per
participant before and after each exclusion.

**Table C. Readings per participant before and after each exclusion.**

| ID | Sex | HbA1c (%) | CGM readings | After warm-up | With E4 data | Usable hours | Analysed | Valid pulse (%) | Valid EDA (%) |
|---|---|---|---|---|---|---|---|---|---|
| 001 | F | 5.5 | 2,561 | 2,512 | 2,005 | 167 | Yes | 29 | 97 |
| 002 | M | 5.6 | 2,119 | 2,070 | 1,852 | 154 | Yes | 52 | 100 |
| 003 | F | 5.9 | 2,302 | 2,278 | 1,392 | 116 | Yes | 25 | 88 |
| 004 | F | 6.4 | 2,164 | 2,115 | 1,331 | 111 | Yes | 28 | 99 |
| 005 | F | 5.7 | 2,558 | 2,534 | 2,356 | 196 | Yes | 24 | 100 |
| 006 | F | 5.8 | 2,847 | 2,822 | 1,611 | 134 | Yes | 15 | 71 |
| 007 | F | 5.3 | 2,207 | 2,158 | 2,016 | 168 | Yes | 38 | 92 |
| 008 | F | 5.6 | 2,505 | 2,480 | 2,116 | 176 | Yes | 34 | 99 |
| 009 | M | 6.1 | 2,306 | 2,282 | 2,065 | 172 | Yes | 27 | 99 |
| 010 | F | 6.0 | 2,148 | 2,076 | 1,950 | 162 | Yes | 25 | 94 |
| 011 | M | 6.0 | 2,843 | 2,819 | 2,132 | 178 | Yes | 28 | 98 |
| 012 | M | 5.6 | 2,169 | 2,121 | 1,910 | 159 | Yes | 27 | 94 |
| 013 | M | 5.7 | 1,979 | 1,954 | 1,848 | 154 | Yes | 36 | 99 |
| 014 | M | 5.5 | 2,240 | 2,215 | 1,551 | 129 | Yes | 31 | 99 |
| 015 | F | 5.5 | 1,673 | 1,577 | 470 | 39 | No (rule 7) | 44 | 47 |
| 016 | M | 5.5 | 2,277 | 2,253 | 1,799 | 150 | Yes, no MEAL | 26 | 87 |
| Total | 9 F, 7 M | 5.3–6.4 | 36,898 | 36,266 | 28,404 | | 15 | | |

## S4 Feature definitions

All window-based features use the 5 min before the CGM timestamp, unless
stated otherwise.

### Physiology (PHYS; 19 features)

- *EDA (9).* Each contiguous EDA segment was low-pass filtered (fourth-order
  Butterworth, 1 Hz, zero phase). The tonic component was taken as a further
  0.05 Hz low-pass of the filtered signal, and the phasic component as the
  difference between them. Skin-conductance responses (SCRs) were peaks of
  the phasic component with a prominence of at least 0.05 µS, at least 1 s
  apart. A prominence of 0.01 µS gave about 6 SCRs per minute in
  participant 001, which we judged to be noise. The nine features are the
  mean, standard deviation (SD), slope, minimum, maximum and range of the
  tonic component; the SCR count; the mean SCR amplitude; and the area of
  the positive phasic component.
- *Pulse (6).* Computed from the E4's inter-beat intervals: mean and SD of
  pulse rate; SDNN; RMSSD, using only successive differences between beats
  detected one after the other; the SD of the beat-wise peak-to-trough BVP
  amplitude; and interval coverage, the summed IBIs divided by the window
  length.
- *Heart rate (1).* The mean of the device HR. The HR file records time to
  the minute only, so the seconds were reconstructed from each row's
  position within its minute.
- *Skin temperature (3).* Mean, SD and slope.

### Activity, time, meals and identity

**Activity (ACT; 5).** We used the acceleration magnitude in units of g
(the E4 reports 1/64 g). The minimum, maximum and mean over the 2 h before
the reading follow Karunarathna and Liang [@karunarathna_glucose_2025]. The
mean and SD over the 5-min window were added.

**Clock time (TIME; 3).** Minutes from midnight, and its sine and cosine
over a 24 h period.

**Elapsed time (ELAPSED; 1).** Minutes since the participant's first CGM
reading. This feature has no physiological meaning. It was registered only
as a probe for leakage between neighbouring readings.

**Meals (MEAL; 7).** Minutes since the last meal event, and the
carbohydrate and sugar logged over the previous 2, 8 and 24 h. These were
computed for the 14 aligned participants only, and set to missing for
readings before the first food entry.

**Identity (ID).** Biological sex and HbA1c. In random-split experiments
only, ID+P adds a one-hot participant indicator. This measures how much a
model gains from knowing who the reading belongs to.

### Composite sets

- FULL-KL approximates Karunarathna and Liang's model: PHYS, ACT, TIME and
  sex, followed by their selection step, which keeps the 30 features
  ranked highest by random-forest importance on the training split only
  [@karunarathna_glucose_2025]. Their 236 features include 87 time-,
  frequency- and non-linear-domain features each for HR and skin
  temperature. Their code is not public, so we kept their windows,
  activity, circadian and sex features, selection step and evaluation, and
  replaced their physiology with ours. This was declared in the
  registration. Our candidate set has 28 features, fewer than 30, so the
  selection step keeps all of them, as the registration specified ("the top
  30, or all, if fewer").
- FULL-B approximates the input domains of Bent et al.
  [@bent_digital_2021]: PHYS, ACT, TIME, MEAL, sex and HbA1c.

## S5 Exploratory and post hoc analyses

These analyses are exploratory. They were specified in one line
each in the registration (§9); their details were fixed in code before any
registered result existed (Table A). They are not corrected for
multiplicity and carry no verdicts.

**EA5: FULL-KL without sex.** Sex was the most important feature in the
published model [@karunarathna_glucose_2025]. Without it, FULL-KL under
LOPO reached R² = −0.011 (−0.099 to 0.040) and RMSE = 23.0 mg/dL, against
R² = 0.071 with sex (difference −0.082, −0.163 to 0.017). Under LOPO, the
small amount of variance that FULL-KL explained came largely from sex, a
group-level shift in mean glucose, rather than from the wrist signals.

**EA2: personalised models.** Trained on the first half of each
participant's own recording and tested on the second half, XGBoost on
physiology, activity and time (PHYS+ACT+TIME) reached R² = 0.141
(−0.036 to 0.242) and RMSE = 21.8 mg/dL. Predicting each participant's own
first-half mean did as well (R² = 0.142, −0.024 to 0.260; difference in
RMSE 0.02 mg/dL, −0.90 to 1.03). Even within a person, and without the
leakage of a random split, the wrist signals added nothing to the person's
mean.

**EA3: CGM reliability ceiling.** If the CGM's error against blood glucose
is multiplicative and normally distributed with the Dexcom G6's overall
MARD of 10% [@wadwa_g6_2018], about 41% of the variance of the analysed CGM
readings is sensor error. A model that knew blood glucose exactly would
then reach R² ≈ 0.59 against the CGM (0.49 around each participant's own
mean). The E1 R² (0.61) is at this ceiling and the ELAPSED+ID+P R² (0.76)
is above it. Under these assumptions, models scored on a random split must
be reproducing part of the CGM's own error, which is correlated over
minutes, rather than glucose alone. The assumptions are strong: part of the
G6's MARD reflects the physiological lag between blood and interstitial
glucose, which would raise the ceiling for an interstitial target.

**EA4: E4 without meal features, and with 016's food log shifted.** On all
15 participants and without MEAL features, physiology and activity
(PHYS+ACT+TIME+ID) reached R² = 0.087 (−0.033 to 0.170), against 0.000
(−0.133 to 0.094) for time and identity alone; the RMSE gain was 1.02 mg/dL
(0.26–2.01). When meals are not logged, the wrist signals therefore recover
some of what meal timing provides, but only about half of the registered
2-mg/dL margin. Adding participant 016 with its food log shifted by −3 h
(15 participants) left the E4 result unchanged: FULL-B reached R² = 0.189
(0.087–0.264), and physiology and activity reduced the RMSE by 0.44 mg/dL
(0.07–0.91) relative to TIME+MEAL+ID.

**EA1: SHAP attribution.** Sex had the largest mean absolute SHAP value
under both schemes: 20% of the total attribution of FULL-KL under the random
split (seed 0) and 33% under LOPO (mean over folds), in line with the
published model [@karunarathna_glucose_2025]. Under the random split the
rest of the attribution was spread over slowly varying inputs: the 2-h
activity summaries, mean skin temperature and minutes from midnight each
carried 5–6%. Summed by group, physiology carried 42% and activity 26% under
the random split, against 36% and 22% under LOPO (Fig B). Attribution
shows what a model uses, not why: an input that changes slowly within a
recording can locate a reading in time as well as reflect physiology.

![**Fig B.** Exploratory analysis EA1: share of the mean absolute SHAP value of FULL-KL (XGBoost) by feature group, under the random split (seed 0) and under LOPO (mean over the 15 folds).](../../results/experiments/figures/figS2_shap_groups.png)

**Post hoc calibration (not registered).** TRIPOD+AI asks for calibration to be reported, which the registration did not include. From the stored test predictions of the registered run, we computed calibration-in-the-large (mean observed minus mean predicted glucose) and the calibration slope (ordinary least-squares slope of observed on predicted glucose), pooled over all test readings, with 95% participant-bootstrap intervals (2,000 resamples; `code/calibration_posthoc.py`). A slope above 1 means the predictions are compressed toward the mean; below 1, too widely spread. The training-mean baseline is omitted because its predictions are nearly constant. The R² recomputed from the same files matched the registered values (Table D note). No registered result depends on this analysis.

**Table D. Post hoc calibration of the registered configurations (95% participant-bootstrap CI).**

| Exp. | Inputs | Evaluation | Calibration-in-the-large, mg/dL (95% CI) | Calibration slope (95% CI) |
|---|---|---|---|---|
| E1 | FULL-KL | RANDOM | 0.00 (−1.08 to 0.95) | 1.18 (1.13 to 1.23) |
| E3 | ELAPSED+ID+P | RANDOM | −0.01 (−0.08 to 0.07) | 1.14 (1.11 to 1.17) |
| E2 | FULL-KL | LOPO | 0.14 (−4.43 to 4.11) | 0.78 (0.34 to 1.20) |
| E2 | FULL-KL (ridge) | LOPO | 0.18 (−3.96 to 4.33) | 0.70 (0.28 to 1.07) |
| E4 | TIME+MEAL+ID | LOPO (14) | −0.82 (−5.23 to 3.43) | 0.89 (0.67 to 1.20) |
| E4 | FULL-B | LOPO (14) | −0.72 (−5.15 to 3.63) | 0.91 (0.69 to 1.23) |

R² recomputed from the stored predictions: FULL-KL RANDOM 0.612, ELAPSED+ID+P RANDOM 0.763, FULL-KL LOPO 0.071, FULL-KL (ridge) LOPO 0.059, TIME+MEAL+ID LOPO (14) 0.177, FULL-B LOPO (14) 0.208, identical to the main text, Table 2. LOPO, leave-one-participant-out; (14), the 14 participants with aligned food logs

## S6 Model card and dataset datasheet

The models in this study are evaluation baselines, not models proposed for clinical use.

| Item | Description |
|---|---|
| Intended use | None clinical. Re-implementations of published glucose-estimation models (FULL-KL, FULL-B), shortcut-only controls and a constant baseline, used only to test how evaluation design affects reported accuracy |
| Inputs | Empatica E4 wrist signals (EDA, blood volume pulse/inter-beat intervals, heart rate, skin temperature, acceleration), clock and elapsed time, food-log meal features, sex, HbA1c and, in random-split controls only, participant identity (main text, Section 2.2; Section S4) |
| Output | Continuous estimate of CGM interstitial glucose (mg/dL) at each 5-min reading; no thresholds or alerts |
| Training and evaluation data | BIG IDEAs v1.1.3 (PhysioNet): 16 adults aged 35–65 years with high-normal glucose or prediabetes, 8–10 days free-living; 15 analysed (14 with meal features) |
| Data provenance and governance | Public, de-identified PhysioNet release under the Open Data Commons Attribution licence; dates shifted by PhysioNet; original collection approved by the dataset authors' institutional review board |
| Label definition | Dexcom G6 CGM value at the reading time; earlier CGM values never used as inputs (estimation, not forecasting) |
| Splits | RANDOM 80/20 of readings (20 seeds), leave-one-participant-out, and five contiguous blocks per recording with 0–240-min buffers |
| Performance | Main text, Tables 2–4: participant-held-out R² 0.071 (FULL-KL) and 0.208 (FULL-B); calibration in Table D |
| Subgroups | Sex is the only sociodemographic variable available; sex attribution in EA1 and the model without sex in EA5. The cohort is too small for subgroup fairness analysis |
| Known limitations | Small cohort, one device model, no participants with diabetes, 0.6% of readings below 70 mg/dL, CGM reference with about 10% MARD, pulse features valid in about a quarter of readings |
| Monitoring considerations | Not applicable (no deployment). Any wearable glucose model intended for use should be monitored on new users against shortcut-only and constant baselines |
| Code and versions | https://github.com/MohannadBanat/bigideas-glucose-audit; archived at https://doi.org/10.5281/zenodo.24448197; Python 3.13.18, scikit-learn 1.9.1, XGBoost 3.4.1 |

## S7 Use of generative AI

The following details the use of a large language model (LLM), as PLOS policy on AI tools requires (tools used, how they were used, and how their outputs were evaluated).

| Item | Details |
|---|---|
| Tool and version | Claude Opus 5.5 (Anthropic, San Francisco, CA, USA) |
| Dates | 22 November to 4 December 2026 |
| Access method | Anthropic's Claude applications (an agentic chat interface that can run code and read and write project files), used interactively by the first author; not used through the API |
| Sampling settings | Application defaults; the interface does not expose temperature or other sampling settings |
| Tasks | Writing the analysis code (feature extraction, experiments, figures) from the registered plan; drafting, condensing and revising the manuscript text and supporting information; checking the code, every reported number and every reference; formatting the manuscript for submission |
| Representative instructions (paraphrased) | "Fill the pre-registration template with proposed values for the authors to review"; "Implement the registered experiments exactly as written in the registration and refuse to run without the OSF DOI"; "Copy every number in the Results from the files written by the analysis code"; "Check every reference against Crossref and report mismatches"; "Condense the manuscript to the journal's word limit without changing any number"; "Reformat the manuscript for PLOS Digital Health without changing any number" |
| Human verification and quality assurance | The analysis plan was registered and approved by all authors before any model was fitted to glucose; the code run is byte-identical to the registered code; a script compared every number in the text with the output files; every reference was checked against Crossref, arXiv or the publisher's record; the authors reviewed the registration, code, outputs and text and take full responsibility for them |
| Not used for | Generating or altering data, images or figures other than through the authors' plotting code |

## References

::: {#refs}
:::
