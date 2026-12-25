---
layout: default
title: Memantine
parent: AI Predictions (L5)
nav_order: 392
drugbank_id: DB01043
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Memantine: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Treatment of patients with moderate to severe Alzheimer's disease"
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
---

# Memantine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Memantine: From Alzheimer's Disease to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Memantine was originally authorised in the EU for moderate to severe Alzheimer's disease. The TxGNN model predicts it may be effective for **pulmonary hypertension** (the top-ranked prediction), but **no clinical trials** and only **2 publications** were found, and neither addresses memantine in this disease directly. The best-supported alternative direction in the data compiled for this report is **migraine disorder** (rank 2): one completed Phase 3 trial and numerous publications.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of patients with moderate to severe Alzheimer's disease |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 (model prediction only) |
| EU Market Status | Marketed (valid licences: 8 of 9) |
| Number of Authorizations | 9 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for memantine: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), label version 2026-11-11; accessed 2026-11-19.) Based on known information, memantine is an NMDA receptor antagonist (a glutamatergic modulator), and its efficacy in moderate to severe Alzheimer's disease has been established through its authorisation.

For pulmonary hypertension, the link is weak. One paper (PMID 33500723) notes that the glutamate/NMDA receptor axis has been associated with pulmonary arterial hypertension, acute lung injury and diabetes, but the study itself concerns insulin sensitivity and lipid metabolism. The other paper concerns MN-08, a nitrate derivative of memantine under development for pulmonary arterial hypertension, studied in a Phase 1 safety study in healthy volunteers. That is a different compound, so it does not demonstrate that memantine itself works. The high TxGNN score is therefore a computational signal, not clinical support.

**Other predicted indications in the data (for context):**

| Rank | Predicted Indication | Score | Evidence Level | Note |
|---|---|---|---|---|
| 2 | Migraine disorder | 0.9952 | L2 | Completed Phase 3 trial (n=33), reviews, meta-analyses; evidence described as limited |
| 4 | Migraine with brainstem aura | 0.9941 | L5 | Evidence extrapolated from migraine without aura |

## Clinical Trial Evidence

Currently no related clinical trials registered for pulmonary hypertension.

For reference, the only completed trial identified across the predicted indications relates to migraine (rank 2):

<!-- review:begin eu-lic-20261106-memantine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The drug is marketed; all 8 licences are currently valid (8 of 8)." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-memantine-1 -->

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04698525](https://clinicaltrials.gov/study/NCT04698525) | Phase 3 | Completed | 33 | Memantine vs sodium valproate for prophylaxis of episodic migraine; directly relevant but small, limiting confidence |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | Preclinical/Mechanistic | Theranostics | NMDA receptor activation regulates insulin sensitivity and lipid metabolism; mentions an NMDAR link to pulmonary arterial hypertension only as background |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | Phase 1 PK/safety (different compound) | Clinical Drug Investigation | MN-08, a nitrate derivative of memantine being developed for pulmonary arterial hypertension, assessed for safety, tolerability and pharmacokinetics in healthy Chinese volunteers |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000378 | Axura | memantine hydrochloride | Valid |
| EMEA/H/C/000463 | Ebixa | memantine hydrochloride | Valid |
| EMEA/H/C/002658 | Marixino | memantine hydrochloride | Valid |
| EMEA/H/C/002660 | Memantine Mylan | memantine hydrochloride | Valid |
| EMEA/H/C/002671 | Memantine ratiopharm | memantine hydrochloride | Valid |
| EMEA/H/C/002680 | Nemdatine | memantine | Valid |
| EMEA/H/C/002711 | Memantine Merz | memantine hydrochloride | Valid |
| EMEA/H/C/002766 | Memantine Accord | memantine hydrochloride | Valid |
| EMEA/H/C/002630 | Memantine LEK | memantine hydrochloride | Withdrawn |

<!-- licenses:end -->

The remaining three authorisations (Axura, Ebixa, Marixino) carry the same indication.

<!-- review:begin eu-lic-20261106-memantine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining three authorisations (Axura, Ebixa, Marixino) carry the same indication and are also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-memantine-2 -->

<!-- review:begin eu-lsmpc-20261225-memantine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Axura (EMA product number EMEA/H/C/000378), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of patients with moderate to severe Alzheimer’s disease.

Source: [Axura — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/axura-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000378; product information updated 20/06/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-memantine-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (derived from drug-disease links in the TxGNN knowledge graph, not from label text): liver disease, gallbladder disease, impaired renal function.
- **Drug Interactions**: 100 interactions were recorded. The listed ones are mostly Minor or Moderate.
  - Moderate: anticholinergic/antispasmodic agents such as hyoscyamine, atropine, glycopyrronium, clidinium, dicyclomine, methscopolamine, propantheline, scopolamine, trospium and mepenzolate.
  - Minor: ranitidine, metformin, cimetidine and potassium citrate.
  - Unclassified: glimepiride, doxycycline, lansoprazole, loperamide, famotidine and acetylsalicylic acid.

Please refer to the SmPC for the full safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The pulmonary hypertension prediction rests on a very high model score alone. No trials exist, and the two retrieved papers do not show that memantine itself works in this disease; one concerns a different compound. The evidence level is L5. 

<!-- review:begin eu-lic-20261106-memantine-3 -->

> **Review correction (2026-12-01)**: Originally stated: "In addition, the drug is marketed, with 8 valid licences out of 8." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-memantine-3 -->

**To proceed, the following is needed:**
- Preclinical studies of memantine itself in pulmonary hypertension models, and review of the MN-08 programme to judge whether it is relevant to memantine
- Mechanism of action data for memantine, to support mechanistic-link analysis
- Warnings and contraindications from the official product information, which are required before safety screening can proceed
- If a more evidence-rich direction is preferred, a separate evaluation of **migraine prophylaxis** (L2): a larger, adequately powered randomised trial is needed, since the existing Phase 3 trial has only 33 participants and the literature describes the evidence as limited

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The drug is marketed; all 8 licences are currently valid (8 of 8)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and are also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with 8 valid licences out of 8" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Axura added as a quotation | Added a sourced section | [Axura — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/axura-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

