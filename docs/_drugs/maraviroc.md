---
layout: default
title: Maraviroc
parent: AI Predictions (L5)
nav_order: 387
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Maraviroc: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Treatment of treatment-experienced adults…"
monitor_inn: "Maraviroc"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroc: From CCR5-Tropic HIV-1 Infection to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

Maraviroc is a CCR5 antagonist originally used, together with other antiretroviral medicines, to treat treatment-experienced patients infected with CCR5-tropic HIV-1.
The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction.
The prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of treatment-experienced adults, adolescents and children aged 2 years and older (weighing at least 10 kg) infected with only CCR5-tropic HIV-1, in combination with other antiretroviral medicines |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Maraviroc is a CCR5 antagonist, which is the basis of its use against CCR5-tropic HIV-1. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for maraviroc: "Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells." ([DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5), label version 2023-11-10; accessed 2026-11-19.)

The data compiled for this report show no direct mechanistic link between CCR5 signalling and the development of multiple endocrine neoplasia (for example MEN1- or RET-driven disease). The high TxGNN score (0.9982; model rank 2366) is a computational prediction only. Its similarity to the original indication has not been assessed. Because no clinical trials or publications are linked, this prediction should be regarded as a hypothesis, not a supported finding.

### Other predicted indications

Other predictions from the model were reviewed. Most also lack supporting evidence (all L5 and "Hold" except where noted):

- **Acne**, **pediatric systemic lupus erythematosus**, **primary cutaneous B-cell lymphoma** and **complement component 4a deficiency**: no trials or literature. CCR5-mediated inflammatory cell recruitment is only a speculative rationale.
- **Primary cutaneous T-cell lymphoma** (and the near-duplicate T-cell non-Hodgkin lymphoma entry): the only linked paper is a 2023 review on ACKR1, not CCR5 or maraviroc.
- **Candidiasis** and **cytomegalovirus infection**: the linked papers concern HIV treatment adverse effects and HIV immune markers. The association likely reflects the HIV context, not a therapeutic effect.
- **HER2-positive breast carcinoma** is the most biologically interesting candidate (evidence level L4, "Research Question"). A 2020 preclinical study (PMID 32404410) reported that autocrine CCL5, a CCR5 ligand, mediates trastuzumab resistance through ERK pathway activation. This gives a plausible preclinical rationale for CCR5 blockade, but it is indirect and has no clinical trials.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for multiple endocrine neoplasia.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000811 | Celsentri | maraviroc | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-maraviroc-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Celsentri (EMA product number EMEA/H/C/000811), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> CELSENTRI film-coated tablets, in combination with other antiretroviral medicinal products, is indicated for treatment-experienced adults, adolescents and children weighing at least 30 kg infected with only CCR5-tropic HIV-1 detectable (see sections 4.2 and 5.1).

Source: [Celsentri — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/celsentri-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000811; product information updated 12/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-maraviroc-1 -->

## Safety Considerations

- **Disease associations from the knowledge graph** (derived from drug-disease contraindication links in the TxGNN knowledge graph, not from label text): multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, kidney disease (including chronic and end-stage renal failure), liver disease (including drug-induced liver injury), gallbladder disease, pyoureter, infectious disease, chronic hepatitis B and hepatitis C virus infection, coronary artery disease, myocardial infarction, myocardial ischemia, coronary thrombosis and hemoglobinopathy.
- **Drug Interactions**: 93 interactions were recorded. Examples include **clarithromycin (Major)**. Moderate interactions include aprepitant, dexamethasone, cimetidine, cobicistat, clotrimazole, miconazole, eliglustat, naltrexone, rolapitant and promethazine. Many of these involve CYP3A-related pathways, which should be confirmed in the SmPC.

Please refer to the SmPC for the full safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for multiple endocrine neoplasia rests only on a computational score, with no clinical trials, no literature and no established mechanistic link.

<!-- review:begin eu-lic-20261106-maraviroc-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for multiple endocrine neoplasia rests only on a computational score, with no clinical trials, no literature and no established mechanistic link. In addition, the only EU authorization for maraviroc has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-maraviroc-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence linking CCR5 signalling to multiple endocrine neoplasia (MEN1 or RET-driven disease)
- Preclinical or clinical studies of maraviroc in this indication
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC to enable safety screening
- Clarification of the available dosage forms and routes
- Consideration of prioritising HER2-positive breast carcinoma (CCR5/CCL5-mediated trastuzumab resistance) as a better-supported research question

<!-- review:begin eu-lic-20261106-maraviroc-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and the available dosage forms and routes" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-maraviroc-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization for maraviroc has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Celsentri added as a quotation | Added a sourced section | [Celsentri — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/celsentri-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

