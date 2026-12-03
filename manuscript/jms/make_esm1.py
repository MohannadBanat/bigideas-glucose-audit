"""Assemble Online Resource 1 (ESM_1.md) for the JMS submission.

Sections S2-S5 are copied verbatim from the JCM manuscript (manuscript/jcm/manuscript_jcm.md),
with only section, table and figure cross-references renumbered for the supplement, so no
number is retyped. The calibration table is read from results/calibration_posthoc/calibration.csv.
Usage: python manuscript/jms/make_esm1.py   (from the repository root)
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
J = (ROOT / "manuscript/jcm/manuscript_jcm.md").read_text()


def sec(start, end):
    i = J.index(start)
    return J[i:J.index(end, i)].strip()


def sub(text, pairs):
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b)
    return text


s22 = sub(sec("### 2.2. Food-Log", "### 2.3."), [
    ("### 2.2. Food-Log and CGM Alignment Check", "## S2 Food-log and CGM alignment check"),
    ("Fourteen participants passed (Figure 1).", "Fourteen participants passed (main text, Fig. 1; whole-day shifts in Fig. S1)."),
    ("participants only (Section 2.4).", "participants only (Section S4)."),
])
s22 = re.sub(r"!\[Figure 1\..*?\]\(.*?\)",
             "![**Fig. S1** Mean glucose rise in the 2 h after logged meals after shifting all logged meal times of a participant by whole days (−21 to +21 days; one panel per participant). Faint segments are shifts that keep fewer than half of the meal events, which the check did not use. For aligned participants the largest rise is at a shift of zero](../../results/time_of_day/fig_lag_sweep_days.png)",
             s22, flags=re.S)
s23 = sub(sec("### 2.3. Pre-Processing", "### 2.4."), [
    ("### 2.3. Pre-Processing and Exclusions", "## S3 Pre-processing, exclusions and feature validity"),
    ("(Section 2.9)", "(Section S1)"),
    ("(EA6, Section 2.8)", "(EA6; main text, Section 3.6 and Table 4)"),
    ("Table 2 (Section 3.1) gives", "Table S4 gives"),
])
s24 = sub(sec("### 2.4. Features", "### 2.5."), [("### 2.4. Features", "## S4 Feature definitions")])
s24 = s24.replace("**Physiology (PHYS; 19 features).**", "### Physiology (PHYS; 19 features)") \
    .replace("**Activity (ACT; 5).**", "### Activity, time, meals and identity\n\n**Activity (ACT; 5).**") \
    .replace("**Composite sets.**", "### Composite sets")
s29 = sub(sec("### 2.9. Information Seen", "### 2.10."), [
    ("### 2.9. Information Seen Before Registration", "## S1 Information seen before registration"),
    ("of Section 2.2", "of Section S2"), ("of Section 2.3", "of Section S3"),
])
s37 = sec("The remaining analyses are exploratory.", "## 4. Discussion")
s37 = sub(s37, [("(Appendix B)", "(Table S1)")])
s37 = re.sub(r"!\[Figure 7\.(.*?)\]\(.*?\)",
             r"![**Fig. S2**\1](../../results/experiments/figures/figS2_shap_groups.png)", s37, flags=re.S)
s37 = s37.replace("(Figure 7)", "(Fig. S2)")
s37 = s37.replace("The remaining analyses are exploratory. They", "These analyses are exploratory. They")

t2 = sec("**Table 2.** Readings", "### 3.2.").replace("**Table 2.** Readings per participant before and after each exclusion.",
                                                   "**Table S4** Readings per participant before and after each exclusion")
a1 = sec("**Table A1.**", "## Appendix B").replace("**Table A1.** Model settings, as registered.", "**Table S2** Model settings, as registered")
b1 = J[J.index("**Table B1.**"):].strip().replace(
    "**Table B1.** Deviations from, and clarifications of, the registered plan.",
    "**Table S1** Deviations from, and clarifications of, the registered plan")
b1 = b1.replace("The pre-results draft of Section 2.5 named only E1", "The pre-results draft of the methods named only E1")
calrow = ("| Calibration (added for this journal) | Not registered | Calibration intercept and slope computed post hoc "
          "from the stored predictions (Table S3; `code/calibration_posthoc.py`) | Required by the Journal of Medical "
          "Systems for AI/ML manuscripts | None: no registered test uses it |\n")
b1 = b1.replace("\n\nNo registered hypothesis", "\n" + calrow + "\nNo registered hypothesis")
b1 = b1.replace("|\n|\n", "|\n")

cal = pd.read_csv(ROOT / "results/calibration_posthoc/calibration.csv")
f = lambda v, lo, hi: f"{v:.2f} ({lo:.2f} to {hi:.2f})".replace("-", "−")
cal_tab = "| Exp. | Inputs | Evaluation | Calibration-in-the-large, mg/dL (95% CI) | Calibration slope (95% CI) |\n|---|---|---|---|---|\n"
for r in cal.itertuples():
    cal_tab += f"| {r.exp} | {r.inputs} | {r.evaluation} | {f(r.citl, r.citl_lo, r.citl_hi)} | {f(r.slope, r.slope_lo, r.slope_hi)} |\n"

esm = f"""---
title: "Online Resource 1"
bibliography: references_jms.bib
csl: springer-basic-brackets.csl
---

**Journal of Medical Systems.** Temporal Leakage Inflates Reported Accuracy of Wrist-Wearable Glucose Estimation: A Pre-Registered Re-Evaluation

Mohannad Banat, Hamza Abu Owida, Ayoub Alsarhan, Dimah Al-Fraihat, Abdulmohsen Algarni

Corresponding authors: Hamza Abu Owida, Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan (QQEMAIL_HAOQQ); Abdulmohsen Algarni, Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia (QQEMAIL_AAQQ)

Supplementary methods and results. Every number is copied from a file under `results/` in the archived code (https://doi.org/10.5281/zenodo.24448197), except Table S3, which was computed after the registered run (see Section S5).

## Deviations from the registration and model settings

{b1}

{a1}

{s29}

{s22}

{s23}

{t2}

{s24}

## S5 Exploratory and post hoc analyses

{s37}

**Post hoc calibration (not registered).** The Journal of Medical Systems asks AI/ML manuscripts to report calibration, which the registration did not include. From the stored test predictions of the registered run, we computed calibration-in-the-large (mean observed minus mean predicted glucose) and the calibration slope (ordinary least-squares slope of observed on predicted glucose), pooled over all test readings, with 95% participant-bootstrap intervals (2,000 resamples; `code/calibration_posthoc.py`). A slope above 1 means the predictions are compressed toward the mean; below 1, too widely spread. The training-mean baseline is omitted because its predictions are nearly constant. The R² recomputed from the same files matched the registered values (Table S3 note). No registered result depends on this analysis.

**Table S3** Post hoc calibration of the registered configurations (95% participant-bootstrap CI)

{cal_tab}
R² recomputed from the stored predictions: {', '.join(f'{r.inputs} {r.evaluation} {r.r2_check:.3f}' for r in cal.itertuples())}, identical to the main text, Table 2. LOPO, leave-one-participant-out; (14), the 14 participants with aligned food logs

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
| Performance | Main text, Tables 2–4: participant-held-out R² 0.071 (FULL-KL) and 0.208 (FULL-B); calibration in Table S3 |
| Subgroups | Sex is the only sociodemographic variable available; sex attribution in EA1 and the model without sex in EA5. The cohort is too small for subgroup fairness analysis |
| Known limitations | Small cohort, one device model, no participants with diabetes, 0.6% of readings below 70 mg/dL, CGM reference with about 10% MARD, pulse features valid in about a quarter of readings |
| Monitoring considerations | Not applicable (no deployment). Any wearable glucose model intended for use should be monitored on new users against shortcut-only and constant baselines |
| Code and versions | https://github.com/MohannadBanat/bigideas-glucose-audit; archived at https://doi.org/10.5281/zenodo.24448197; Python 3.13.18, scikit-learn 1.9.1, XGBoost 3.4.1 |

## S7 Use of generative AI

As required by the journal, the following details the use of a large language model (LLM).

| Item | Details |
|---|---|
| Tool and version | Claude Opus 5.5 (Anthropic, San Francisco, CA, USA) |
| Dates | 22 November to 3 December 2026 |
| Access method | Anthropic's Claude applications (an agentic chat interface that can run code and read and write project files), used interactively by the first author; not used through the API |
| Sampling settings | Application defaults; the interface does not expose temperature or other sampling settings |
| Tasks | Writing the analysis code (feature extraction, experiments, figures) from the registered plan; drafting and condensing the manuscript text; checking the code, every reported number and every reference; formatting the manuscript for submission |
| Representative instructions (paraphrased) | "Fill the pre-registration template with proposed values for the authors to review"; "Implement the registered experiments exactly as written in the registration and refuse to run without the OSF DOI"; "Copy every number in the Results from the files written by the analysis code"; "Check every reference against Crossref and report mismatches"; "Condense the manuscript to the journal's word limit without changing any number" |
| Human verification and quality assurance | The analysis plan was registered and approved by all authors before any model was fitted to glucose; the code run is byte-identical to the registered code; a script compared every number in the text with the output files; every reference was checked against Crossref, arXiv or the publisher's record; the authors reviewed the registration, code, outputs and text and take full responsibility for them |
| Not used for | Generating or altering data, images or figures other than through the authors' plotting code |

## References

::: {{#refs}}
:::
"""
out = Path(__file__).resolve().parent / "ESM_1.md"
out.write_text(esm)
print("wrote", out, len(esm.split()), "words")
