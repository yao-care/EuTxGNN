---
layout: default
title: Metformin
parent: AI Predictions (L5)
nav_order: 396
drugbank_id: DB00331
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-20
description: "Metformin: predicted new indication Focal stiff limb syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus (adjunct to diet and exercise to improve gly…"
monitor_inn: "Metformin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
---

# Metformin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Metformin: From Type 2 Diabetes Mellitus to Focal Stiff Limb Syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin is a widely used oral glucose-lowering medicine, which has been approved in the EU (mainly in fixed-dose combinations) for type 2 diabetes mellitus (current status: see the Quick Overview and the table under EU Market Information).
The TxGNN model predicts it may be effective for **focal stiff limb syndrome**,
but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on the model score alone.

<!-- review:begin eu-lic-20261201e-metformin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "approved in the EU (mainly in fixed-dose combinations) for type 2 diabetes mellitus." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-metformin-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (adjunct to diet and exercise to improve glycaemic control in adults inadequately controlled on maximal tolerated metformin alone, or in combination with other glucose-lowering medicines) |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 19 of 23) |
| Number of Authorizations | 23 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), label version 2026-09-21; accessed 2026-11-19.) Based on known information, metformin is an insulin-sensitizing glucose-lowering agent. Its efficacy in type 2 diabetes is established, and mechanistically it may be applicable to **focal stiff limb syndrome** only through indirect links.

Focal stiff limb syndrome belongs to the stiff-person spectrum of disorders, which are usually autoimmune. These disorders often co-occur with autoimmune diabetes. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. One speculative link is the anti-inflammatory effect of metformin through AMPK activation. No direct mechanistic evidence was found in the data compiled for this report, and the prediction should be treated as an unvalidated hypothesis.

The same score appears for classic stiff person syndrome (0.9945), which supports the view that the association is driven by the shared diabetes and autoimmunity context rather than by a demonstrated effect on stiffness or spasms.

## Other Predicted Indications (for context)

| Rank | Predicted Disease | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9945 | L5 | Association with anti-GAD autoimmunity and type 1 diabetes; not evidence that metformin treats the neurological condition |
| 3 | Opsismodysplasia | 0.9940 | L5 | Speculative link through INPPL1/SHIP2 insulin-PI3K signalling |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9940 | L5 | Likely driven by the diabetes association; no established role for metformin |
| 5–7, 9 | Localized lipodystrophies (drug-induced, centrifugal, pressure-induced, idiopathic) | 98.90–0.9906 | L5 | Insulin-sensitivity link is plausible, but these forms are localized and typically not metabolic |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for focal stiff limb syndrome.

## EU Market Information

The five main entries are listed below.

<!-- review:begin eu-lic-20261106-metformin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The drug is marketed: all 19 licences (19 of 19) are valid. The five main entries are listed below." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-metformin-1 -->

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000655 | Competact | pioglitazone; metformin hydrochloride | Valid |
| EMEA/H/C/000807 | Eucreas | vildagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/000861 | Janumet | sitagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/000862 | Velmetia | sitagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/000896 | Efficib | sitagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/001049 | Zomarist | vildagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/001050 | Icandra | vildagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/001235 | Ristfor | sitagliptin; metformin hydrochloride | Valid |
| EMEA/H/C/002059 | Komboglyze | metformin hydrochloride; saxagliptin hydrochloride | Valid |
| EMEA/H/C/002279 | Jentadueto | linagliptin; metformin | Valid |
| EMEA/H/C/002654 | Vipdomet | alogliptin benzoate; metformin hydrochloride | Valid |
| EMEA/H/C/002656 | Vokanamet | canagliflozin; metformin hydrochloride | Valid |
| EMEA/H/C/002672 | Xigduo | metformin hydrochloride; dapagliflozin propanediol monohydrate | Valid |
| EMEA/H/C/003770 | Synjardy | empagliflozin; metformin | Valid |
| EMEA/H/C/004162 | Ebymect | dapagliflozin propanediol monohydrate; metformin hydrochloride | Valid |
| EMEA/H/C/004314 | Segluromet | ertugliflozin l-pyroglutamic acid; metformin hydrochloride | Valid |
| EMEA/H/C/005678 | Sitagliptin / Metformin hydrochloride Mylan | sitagliptin hydrochloride monohydrate; metformin hydrochloride | Valid |
| EMEA/H/C/005738 | Vildagliptin / Metformin hydrochloride Accord | metformin hydrochloride; vildagliptin | Valid |
| EMEA/H/C/005778 | Sitagliptin / Metformin hydrochloride Sun | sitagliptin fumarate; metformin hydrochloride | Valid |
| EMEA/H/C/000522 | Avandamet | rosiglitazone; metformin hydrochloride | Expired |

Showing 20 of 23 EMA authorisations.

<!-- licenses:end -->

## Safety Considerations

- **Disease-level cautions from the knowledge graph** (these are graph-based contraindication links, not label text): liver failure and liver disease, kidney disease, congestive heart failure, pancreatitis, gallbladder disease, pyoureter, adrenocortical insufficiency, thymus gland disease, and a group of pituitary hormone deficiency and hypogonadotropic hypogonadism conditions.
- **Drug Interactions** (100 interactions recorded; examples from the data):
  - **Major**: acetazolamide, ethanol
  - **Moderate**: dolutegravir, abemaciclib, phenylephrine, ranitidine, formoterol, pseudoephedrine, ketorolac, nifedipine, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, salbutamol, hydrochlorothiazide, acetohexamide
  - **Minor**: acarbose, topical hydrocortisone, topical alclometasone

Label-based warnings and contraindications were not available in the data compiled for this report. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score of 0.9945, with no clinical trials or publications. The mechanistic link, through shared autoimmune and diabetes associations, is indirect and unproven.

<!-- review:begin eu-lic-20261106-metformin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanistic link, through shared autoimmune and diabetes associations, is indirect and unproven. In addition, all EU authorizations for metformin-containing products are currently cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-metformin-2 -->

**To proceed, the following is needed:**
- Targeted literature review on metformin or AMPK modulators in stiff-person spectrum disorders and autoimmune neurological conditions
- Mechanism of action data and a clear mechanistic rationale for stiff-limb disorders
- Preclinical or early clinical evidence of any effect on stiffness, spasms, or autoimmunity
- Review of the current EU regulatory status, including whether any metformin-containing product is still marketed
- Label-based safety review (SmPC warnings and contraindications), especially for renal and hepatic impairment, and a comparison with current standard therapy for stiff-person spectrum disorders

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The drug is marketed: all 19 licences (19 of 19) are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "In addition, all EU authorizations for metformin-containing products are currently cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-01 | "approved in the EU (mainly in fixed-dose combinations) for type 2 diabetes mellitus." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

