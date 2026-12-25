---
layout: default
title: Prucalopride
parent: AI Predictions (L5)
nav_order: 502
drugbank_id: DB06480
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Prucalopride: predicted new indication Hypoalphalipoproteinemia (evidence level L5). Approved use: Symptomatic treatment of chronic constipation in adults in whom laxat…"
monitor_inn: "Prucalopride"
predicted_indications: ["hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "duodenal ulcer (disease)", "oral candidiasis", "obsolete familial combined hyperlipidemia", "amyloidosis (disease)", "strongyloidiasis", "HIV infectious disease", "primary amyloidosis", "acquired amyloid peripheral neuropathy"]
---

# Prucalopride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Prucalopride: From Chronic Constipation to Hypoalphalipoproteinemia
{: .text-alpha }

## One-Sentence Summary

Prucalopride is a selective 5-HT4 receptor agonist (a gastrointestinal prokinetic), originally used for the symptomatic treatment of chronic constipation in adults whom laxatives fail to relieve.
The TxGNN model predicts it may be effective for **hypoalphalipoproteinemia** (low HDL cholesterol), but there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Symptomatic treatment of chronic constipation in adults in whom laxatives fail to provide adequate relief |
| Predicted New Indication | Hypoalphalipoproteinemia |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for prucalopride: "Prucalopride, a selective serotonin type 4 (5-HT 4 ) receptor agonist, is a gastrointestinal (GI) prokinetic agent that stimulates colonic peristalsis (high-amplitude propagating contractions [HAPCs]), which increases bowel motility. Prucalopride was devoid of effects mediated via 5-HT 2A, 5-HT 2B, 5-HT 3, motilin or CCK-A receptors in vitro at concentrations exceeding 5-HT 4 receptor affinity by 150-fold or greater." ([DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b), label version 2025-07-17; accessed 2026-11-19.) Based on general pharmacology, prucalopride is a selective 5-HT4 receptor agonist that enhances gastrointestinal motility, and its efficacy in chronic constipation is established.

For the top-ranked prediction, hypoalphalipoproteinemia, no plausible mechanistic link could be identified. HDL metabolism and lipoprotein regulation have no known connection to 5-HT4 agonism, so the high score looks like an artifact of the TxGNN model (deep learning) prediction rather than a pharmacological signal. The other top predictions are similarly weak:

- **Lipid disorders** (homozygous familial hypercholesterolemia, familial combined hyperlipidemia): no mechanistic rationale. The first stems from LDL receptor pathway defects, and the second is an obsolete ontology term.
- **Infections** (oral candidiasis, strongyloidiasis, HIV): prucalopride has no antifungal, antiparasitic or antiviral action.
- **Duodenal ulcer**: only a speculative link through upper GI motility. Ulcers are driven by acid and *H. pylori*, and prokinetics are not an established therapy.
- **Amyloidosis-related conditions** (amyloidosis, primary amyloidosis, acquired amyloid peripheral neuropathy): the only indirectly plausible group. Amyloidosis can cause GI dysmotility such as chronic intestinal pseudo-obstruction, where a prokinetic might relieve symptoms. This would be symptom management, not treatment of the amyloid disease itself.

## Clinical Trial Evidence

Currently no related clinical trials registered for hypoalphalipoproteinemia, nor for any of the other top-10 predicted indications.

## Literature Evidence

Currently no related literature available for hypoalphalipoproteinemia.

For context, literature was found only for the amyloidosis-related predictions (ranks 6 and 9). It does not demonstrate prucalopride efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40376135](https://pubmed.ncbi.nlm.nih.gov/40376135/) | 2025 | Case report | Cureus | A 61-year-old man with amyloidosis presenting as chronic intestinal pseudo-obstruction after repeated hospitalizations and laparotomies without a diagnosis |
| [34231480](https://pubmed.ncbi.nlm.nih.gov/34231480/) | 2021 | Cohort | Turk J Gastroenterol | Specific GI motility disorders (gastroparesis, pseudo-obstruction, colonic inertia) are often misdiagnosed as functional GI disorders by community physicians |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001012 | Resolor | prucalopride succinate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-prucalopride-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Resolor (EMA product number EMEA/H/C/001012), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Resolor is indicated for symptomatic treatment of chronic constipation in adults in whom laxatives fail to provide adequate relief.

Source: [Resolor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/resolor-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001012; product information updated 12/09/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-prucalopride-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease edges in the TxGNN knowledge graph, not label text): ulcerative colitis, inflammatory bowel disease, intestinal perforation.
- **Drug Interactions**: 98 interactions were recorded. Those listed below are from the first 20 reviewed, with no Major-level interactions among them.
  - Moderate: anticholinergic or antimuscarinic agents (aclidinium, atropine, benzatropine, biperiden, clidinium, glycopyrronium, hyoscyamine), which oppose the prokinetic effect, and hormonal contraceptives (levonorgestrel, norethisterone, ethinylestradiol).
  - Minor: nifedipine, afatinib, alpelisib, amiodarone, cobicistat, captopril, diltiazem, spironolactone, carvedilol, conivaptan.

Please refer to the SmPC for label warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, hypoalphalipoproteinemia, has no clinical trials, no literature and no plausible mechanistic link (Evidence Level L5). The high TxGNN score (0.9982) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information.

<!-- review:begin eu-lic-20261201s-prucalopride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "In addition, the drug is marketed in this country, with 1 valid licence out of 1." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-prucalopride-1 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA) from DrugBank
- Label warnings and contraindications from the SmPC, which are required for safety screening
- Confirmation of the current EU regulatory status of prucalopride products
- If a lead is wanted, the amyloidosis-related GI dysmotility indications (Evidence Level L4) are the more credible research question. They would need to be framed as symptom management and supported by targeted studies of prucalopride in that setting.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b) |
| 2026-12-01 | “marketed, 1 valid licence out of 1” → pointer | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Resolor added as a quotation | Added a sourced section | [Resolor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/resolor-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

