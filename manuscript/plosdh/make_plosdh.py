"""Derive the PLOS Digital Health source files from the JMS sources (manuscript/jms/).

The science text is copied from manuscript/jms/*.md; only journal-specific wording, labels and
cross-references are changed, each by an asserted replacement, so no number is retyped.
Writes manuscript/plosdh/{manuscript_plosdh.md, S1_Appendix.md, S1_Checklist.md}.
Usage (repository root): python manuscript/plosdh/make_plosdh.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
JMS = HERE.parent / "jms"


def sub(text, pairs, count_ok=False):
    for a, b in pairs:
        assert a in text, f"missing: {a[:70]!r}"
        text = text.replace(a, b)
    return text


def common(t):
    """Online Resource / supplementary labels -> PLOS supporting-information labels."""
    L = lambda m: 'ABDC'[int(m.group(1)) - 1]
    t = re.sub(r"Online\s+Resource\s+1\s+\(Table S([1-4])\)", lambda m: f"Table {L(m)} in S1 Appendix", t)
    t = re.sub(r"Online\s+Resource\s+1,\s+Table S([1-4])", lambda m: f"Table {L(m)} in S1 Appendix", t)
    t = re.sub(r"Online\s+Resource\s+1\s+\(Section (S[0-9])\)", r"S1 Appendix, Section \1", t)
    t = re.sub(r"Online\s+Resource\s+1,\s+Section (S[0-9])", r"S1 Appendix, Section \1", t)
    t = re.sub(r"Online\s+Resource\s+([12])", lambda m: "S1 Appendix" if m.group(1) == "1" else "S1 Checklist", t)
    t = t.replace("Online Resource 1", "S1 Appendix").replace("Online Resource 2", "S1 Checklist")
    t = re.sub(r"Table S([1-4])", lambda m: f"Table {'ABDC'[int(m.group(1)) - 1]}", t)
    t = t.replace("Fig. S1", "Fig A").replace("Fig. S2", "Fig B")
    t = re.sub(r"Figs?\. (\d)", lambda m: ("Figs " if m.group(0).startswith("Figs") else "Fig ") + m.group(1), t)
    return t


# ---------------------------------------------------------------- main manuscript
M = (JMS / "manuscript_jms.md").read_text()
body = M[M.index("## 1 Introduction"):M.index("<!-- END MAIN TEXT -->")]
abstract = M[M.index("## Abstract") + len("## Abstract"):M.index("**Keywords**")].strip()

body = sub(body, [
    ("## 2 Methods", "## 2 Materials and methods"),
    ("(Online Resource 2).", "(S1 Checklist)."),
    ("Calibration (intercept and slope of\nobserved on predicted glucose) was not registered; it was added after the\nresults, at the journal's request, and is reported in Online Resource 1\n(Table S3).",
     "Calibration (intercept and slope of\nobserved on predicted glucose) was not registered; it was added after the\nresults were known, because TRIPOD+AI asks for calibration to be reported,\nand is reported in Table D in S1 Appendix."),
    ("### 2.6 Implementation, reporting and use of generative AI", "### 2.6 Implementation and reporting"),
])
# split AI use out of 2.6 into its own PLOS-style disclosure subsection, plus an ethics statement
ai_old = body[body.index("A large language model, Claude Opus 5.5"):body.index("## 3 Results")]
body = body.replace(ai_old, "")
body = body.replace("the public were involved. ", "the public were involved.\n\n")
ethics = """### 2.7 Ethics statement

This study is a secondary analysis of a public, de-identified dataset
released on PhysioNet under the Open Data Commons Attribution licence; the
authors had no contact with participants and no access to identifying
information, so no new ethical approval was sought. The original data
collection was approved by the Duke University Health System Institutional
Review Board (Pro00101398), and written informed consent was obtained from
all participants [@bent_digital_2021].

### 2.8 Use of generative AI

QQAIQQ

"""
ai_new = """A large language model, Claude Opus 5.5 (Anthropic), was used between 22
November and 4 December 2026 through Anthropic's Claude applications
(agentic chat interface with code execution, default settings). It was used
to write the analysis code (feature extraction, experiments, figures) from the
registered plan, to draft and revise the manuscript text and supporting
information, to check the code, numbers and references, and to format the
manuscript for submission; it did not generate or alter data. Representative
instructions are listed in S1 Appendix (Section S7). Its outputs were
evaluated as follows: the analysis plan was registered and approved by all
authors before any model was fitted to glucose; the code that produced the
results is byte-identical to the registered code; every number in the text
was checked by script against the files written by the analysis code; every
reference was checked against Crossref, arXiv or the publisher's record; and
the authors reviewed the registration, code, outputs and text and take full
responsibility for them."""
ethics = ethics.replace("QQAIQQ", ai_new)
body = body.replace("## 3 Results", ethics + "## 3 Results")

# figures: captions only (figure files are uploaded separately), PLOS "Fig n. Title." format
CAPS = {
    "Fig. 1": ("Food-log and CGM alignment check for each participant.",
               "Mean glucose rise in the 2 h after logged meals, recomputed after shifting all logged meal times of a participant by −12 to +12 h (one panel per participant). The dashed line is the same statistic at random times in the same recording. For aligned participants the curve peaks at a shift near zero. For 015, no logged meal falls inside the CGM recording. For 016, there is no peak at zero."),
    "Fig. 2": ("R² of every registered configuration.",
               "Orange: random 80/20 split of readings (E1, E3). Blue: participant held out (E2, E4, E5). \"(14)\": the 14 participants with aligned food logs. Points are pooled over all test readings; bars are 95% participant-bootstrap intervals."),
    "Fig. 3": ("RMSE for each held-out participant under leave-one-participant-out evaluation.",
               "Each marker is one participant; the bar is the median. The two right-hand columns use the 14 participants with aligned food logs."),
    "Fig. 4": ("Clarke error grids for the training-mean baseline and FULL-KL under LOPO.",
               "Both models are evaluated with each of the 15 participants held out in turn. The two place the same share of readings in zones A + B."),
    "Fig. 5": ("R² of FULL-KL inputs without sex against the buffer between training and test blocks.",
               "BLOCKED evaluation with 0–240 min removed between training and test blocks; bars are 95% participant-bootstrap intervals."),
    "Fig. 6": ("The eight registered tests.",
               "Each panel shows the estimate and its two-sided 95% participant-bootstrap interval; the dashed orange line is the registered margin. Blue: supported after Holm correction; grey: not supported or not established."),
}
imgs = re.findall(r"!\[\*\*(Fig\. \d)\*\* .*?\]\(.*?\)\{width=15\.5cm\}\n", body, flags=re.S)
assert len(imgs) == 6, imgs
for lab in imgs:
    pat = re.compile(r"!\[\*\*" + re.escape(lab) + r"\*\* .*?\]\(.*?\)\{width=15\.5cm\}\n", re.S)
    title, legend = CAPS[lab]
    body = pat.sub(lambda m: f"**{lab.replace('.', '')}. {title}** {legend}\n", body, count=1)
# tables: "Table n. Title."
body = re.sub(r"^\*\*Table (\d)\*\* (.+)$", r"**Table \1. \2.**", body, flags=re.M)
body = common(body)

HEAD = """---
title: "Temporal leakage inflates reported accuracy of wrist-wearable glucose estimation: A pre-registered re-evaluation"
bibliography: references_plosdh.bib
csl: plos.csl
---

<!--
PLOS Digital Health version, derived by manuscript/plosdh/make_plosdh.py from manuscript/jms/manuscript_jms.md.
No registered or exploratory number was changed. E-mail addresses never appear in this public file.
-->

**Short title:** Temporal leakage in wrist-wearable glucose estimation

Mohannad Banat^1^, Hamza Abu Owida^1\\*^, Ayoub Alsarhan^2^, Dimah Al-Fraihat^3^, Abdulmohsen Algarni^4^

^1^ Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman, Jordan

^2^ Department of Information Technology, Faculty of Prince Al-Hussein Bin Abdallah II for Information Technology, The Hashemite University, Zarqa, Jordan

^3^ Department of Software Engineering, Faculty of Information Technology, Isra University, Amman, Jordan

^4^ Department of Computer Science, King Khalid University, Abha, Saudi Arabia

\\* Corresponding author

E-mail: QQEMAIL_HAOQQ (Hamza Abu Owida)

## Abstract

"""
AUTHOR_SUMMARY = """## Author summary

Several studies report that a smartwatch-style wristband can estimate blood
sugar accurately, which would spare people with or at risk of diabetes the
needle-based sensors they use now. We asked where that accuracy comes from.
We used a public dataset in which 16 adults wore both a wristband and a
glucose sensor for 8 to 10 days, and we wrote down our analysis plan before
training any model. When readings from the same people were mixed into both
the training and the test data, as in earlier work, models looked accurate.
But a model that knew only who the person was and how long they had been
wearing the sensor did even better, without using any signal from the
wristband. When we tested on people the model had never seen, which is what a
real device faces with every new user, the wristband signals added almost
nothing: errors were close to those of simply guessing the average glucose
value. A widely used clinical accuracy chart also rated this constant guess
as acceptable for 99% of readings. We conclude that wearable glucose
estimates should be tested on new people and compared with simple baselines
before anyone relies on them.
"""
END = """
## Acknowledgments

The authors thank the creators of the BIG IDEAs dataset for making it openly available.

## References

::: {#refs}
:::

## Supporting information

**S1 Appendix. Supplementary methods and results.** Deviations from the registration (Table A), model settings (Table B), per-participant cohort table (Table C), post hoc calibration (Table D), information seen before registration, food-log and CGM alignment check with whole-day shifts (Fig A), pre-processing, exclusions and feature definitions, exploratory analyses EA1–EA5 (Fig B), model card and dataset datasheet, and details of the use of generative AI.

**S1 Checklist. Completed TRIPOD+AI checklist.** Where each TRIPOD+AI item is reported in the manuscript and S1 Appendix.
"""
out = HEAD + abstract + "\n\n" + AUTHOR_SUMMARY + "\n" + body.rstrip() + "\n" + END
for para in out.split("\n\n"):
    assert para.count("(") == para.count(")"), ("unbalanced parentheses", para[:120])
assert "Online Resource" not in out and "Journal of Medical Systems" not in out and "Fig. " not in out
assert "R.G.P" not in out and "Deanship" not in out, "funding must not appear in a PLOS manuscript file"
(HERE / "manuscript_plosdh.md").write_text(out)

# ---------------------------------------------------------------- S1 Appendix
E = (JMS / "ESM_1.md").read_text()
E = sub(E, [
    ('title: "Online Resource 1"\nbibliography: references_jms.bib\ncsl: springer-basic-brackets.csl',
     'title: "S1 Appendix. Supplementary methods and results"\nbibliography: references_plosdh.bib\ncsl: plos.csl'),
    ("**Journal of Medical Systems.** Temporal Leakage Inflates Reported Accuracy of Wrist-Wearable Glucose Estimation: A Pre-Registered Re-Evaluation",
     "Supporting information for: Temporal leakage inflates reported accuracy of wrist-wearable glucose estimation: A pre-registered re-evaluation"),
    ("| Calibration (added for this journal) | Not registered | Calibration intercept and slope computed post hoc from the stored predictions (Table S3; `code/calibration_posthoc.py`) | Required by the Journal of Medical Systems for AI/ML manuscripts | None: no registered test uses it |",
     "| Calibration (added post hoc) | Not registered | Calibration intercept and slope computed post hoc from the stored predictions (Table S3; `code/calibration_posthoc.py`) | TRIPOD+AI asks for calibration to be reported | None: no registered test uses it |"),
    ("The Journal of Medical Systems asks AI/ML manuscripts to report calibration, which the registration did not include.",
     "TRIPOD+AI asks for calibration to be reported, which the registration did not include."),
    ("As required by the journal, the following details the use of a large language model (LLM).",
     "The following details the use of a large language model (LLM), as PLOS policy on AI tools requires (tools used, how they were used, and how their outputs were evaluated)."),
    ("| Dates | 22 November to 3 December 2026 |", "| Dates | 22 November to 4 December 2026 |"),
    ("drafting and condensing the manuscript text;", "drafting, condensing and revising the manuscript text and supporting information;"),
    ("\"Condense the manuscript to the journal's word limit without changing any number\"",
     "\"Condense the manuscript to the journal's word limit without changing any number\"; \"Reformat the manuscript for PLOS Digital Health without changing any number\""),
])
E = sub(E, [("Corresponding authors: Hamza Abu Owida, Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan (QQEMAIL_HAOQQ); Abdulmohsen Algarni, Department of Computer Science, King Khalid University, Abha 61421, Saudi Arabia (QQEMAIL_AAQQ)",
     "Corresponding author: Hamza Abu Owida, Department of Medical Engineering, Faculty of Engineering, Al-Ahliyya Amman University, Amman 19328, Jordan (QQEMAIL_HAOQQ)")])  # sole corresponding author (authors' decision, 6 Dec 2026)
E = E.replace("(main text, Fig. 1;", "(main text, Fig 1;")
E = common(E)
E = re.sub(r"!\[\*\*Fig ([AB])\*\* ", r"![**Fig \1.** ", E)
E = re.sub(r"^\*\*Table ([A-D])\*\* (.+)$", r"**Table \1. \2.**", E, flags=re.M)
assert "Online Resource" not in E and "Journal of Medical Systems" not in E and "Table S" not in E
(HERE / "S1_Appendix.md").write_text(E.replace("](../../results", "](../../results"))

# ---------------------------------------------------------------- S1 Checklist (TRIPOD+AI)
C = (JMS / "ESM_2.md").read_text()
C = sub(C, [
    ('title: "Online Resource 2"', 'title: "S1 Checklist. Completed TRIPOD+AI checklist"'),
    ("**Online Resource 2.** Journal of Medical Systems. Completed TRIPOD+AI checklist",
     "**S1 Checklist.** Completed TRIPOD+AI checklist"),
    ("(unstructured, as the journal requires)", "(unstructured, without headings, as PLOS requires)"),
    ("| 17 | Ethical approval | Statements and Declarations: Ethics approval; Consent to participate. |",
     "| 17 | Ethical approval | Section 2.7 (Ethics statement): secondary analysis of public de-identified data; original collection approved by the Duke University Health System IRB (Pro00101398) with written informed consent. |"),
    ("| 18a | Funding | Statements and Declarations: Funding. |",
     "| 18a | Funding | Financial Disclosure statement in the submission form (PLOS publishes it as the Funding section). |"),
    ("| 18b | Conflicts of interest | Statements and Declarations: Competing interests. |",
     "| 18b | Conflicts of interest | Competing Interests statement in the submission form. |"),
    ("| 18e | Data sharing | Statements and Declarations: Data availability (PhysioNet doi:10.13026/aw6y-fc44). |",
     "| 18e | Data sharing | Data Availability Statement in the submission form (PhysioNet doi:10.13026/aw6y-fc44; Zenodo doi:10.5281/zenodo.24448197); Section 2.6. |"),
    ("| 18f | Code sharing | Section 2.6 and Statements and Declarations: Code availability (Zenodo, GitHub). |",
     "| 18f | Code sharing | Section 2.6 and the Data Availability Statement (Zenodo, GitHub; MIT licence). |"),
])
C = sub(C, [("Corresponding authors: Hamza Abu Owida (Al-Ahliyya Amman University, Amman, Jordan; QQEMAIL_HAOQQ) and Abdulmohsen Algarni (King Khalid University, Abha, Saudi Arabia; QQEMAIL_AAQQ).",
     "Corresponding author: Hamza Abu Owida (Al-Ahliyya Amman University, Amman, Jordan; QQEMAIL_HAOQQ).")])
C = common(C)
assert "Online Resource" not in C and "Journal of Medical Systems" not in C and "Table S" not in C
assert "Statements and Declarations" not in C, re.findall(r".*Statements and Declarations.*", C)
assert all("QQEMAIL_AAQQ" not in x for x in (out, E, C)), "Hamza Abu Owida is the sole corresponding author"
(HERE / "S1_Checklist.md").write_text(C)
print("wrote manuscript_plosdh.md, S1_Appendix.md, S1_Checklist.md")
