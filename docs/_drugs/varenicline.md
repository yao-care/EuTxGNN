---
layout: default
title: Varenicline
parent: AI Predictions (L5)
nav_order: 658
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Varenicline: predicted new indication Migraine disorder (evidence level L5). Approved use: Smoking cessation in adults"
monitor_inn: "Varenicline"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "diffuse alopecia areata", "alopecia", "open-angle glaucoma", "primary hereditary glaucoma", "headache disorder", "pulmonary hypertension"]
---

# Varenicline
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

## Varenicline: From Smoking Cessation to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Varenicline is a prescription medicine originally used to help adults stop smoking.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **0 clinical trials** and only **1 linked publication** (a case report of a safety event, not evidence of benefit), so this prediction rests on computation alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Smoking cessation in adults |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Varenicline acts on nicotinic acetylcholine receptors. It is a partial agonist at the alpha4beta2 receptor and a full agonist at the alpha7 receptor. Its benefit in smoking cessation comes from easing cravings and withdrawal while reducing the reward from smoking. This description comes from the mechanistic rationale in the prediction data. According to the Mechanism of Action section of the US FDA-approved prescribing information for varenicline: "Varenicline binds with high affinity and selectivity at α4β2 neuronal nicotinic acetylcholine receptors. The efficacy of CHANTIX in smoking cessation is believed to be the result of varenicline's activity at α4β2 sub-type of the nicotinic receptor where its binding produces agonist activity, while simultaneously preventing nicotine binding to these receptors." ([DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696), label version 2026-01-23; accessed 2026-11-19.)

The link to migraine is speculative. Nicotinic cholinergic signalling may play a role in modulating pain pathways involving the trigeminal nerve and blood vessels, but no clinical data support this. The TxGNN score is very high, yet it is a computational prediction only.

The one linked publication is a case report of cardiac arrest in a patient taking varenicline. It is a safety signal rather than evidence of migraine efficacy, and it raises a cardiovascular concern. For headache more broadly, the linked literature (13 papers) mostly reports headache as a common side effect of varenicline in smoking cessation studies, which is the opposite of a repurposing signal.

Other predictions in the list (all L5, all Hold) include migraine with brainstem aura, alopecia-related conditions, glaucoma, headache disorder and pulmonary hypertension. None has clinical trials, and several have no plausible mechanistic link.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19585710](https://pubmed.ncbi.nlm.nih.gov/19585710/) | 2009 | Case report | Therapie | Cardiac arrest in a patient taking varenicline; an adverse event report, not evidence of migraine benefit |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000699 | Champix | varenicline | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-varenicline-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Champix (EMA product number EMEA/H/C/000699), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> CHAMPIX is indicated for smoking cessation in adults.

Source: [Champix — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/champix-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000699; product information updated 11/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-varenicline-1 -->

## Safety Considerations

- **Possible contraindication signals from the knowledge graph** (drug-disease links in the TxGNN knowledge graph, not taken from product label text): anxiety disorder, neurotic disorder, dysthymic disorder, bipolar disorder, major affective disorder, substance abuse/dependence, schizophrenia, acute coronary syndrome, peripheral vascular disease, intermittent claudication, and peripheral arterial disease. These flag psychiatric and cardiovascular cautions that need verification against the official label.
- **Cardiovascular concern**: the only linked publication for the predicted indication reports cardiac arrest with varenicline.
- **Drug interactions**: the data compiled for this report lists 100 potential interactions. Only cimetidine is graded (Minor). The rest, such as phentermine, metformin, morphine, simvastatin, prednisone and epinephrine, have no severity grade and need review.

For full warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. No trials exist, and the single linked paper is a cardiac safety case report. The knowledge graph flags psychiatric and cardiovascular cautions, so there is no basis to advance.

<!-- review:begin eu-lic-20261106-varenicline-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Varenicline's EU authorization is cancelled, and the knowledge graph flags psychiatric and cardiovascular cautions, so there is no basis to advance." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-varenicline-2 -->

**To proceed, the following is needed:**
- Official EU safety information (warnings and contraindications from the SmPC), which is currently missing and blocks safety screening
- Detailed mechanism of action data
- Preclinical or early clinical evidence that varenicline reduces migraine, given that headache is a known adverse effect
- A cardiovascular and neuropsychiatric risk assessment for a migraine population
- Clarification of the regulatory pathway for any new use

<!-- review:begin eu-lic-20261106-varenicline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of why the EU authorization was cancelled and of the regulatory pathway for any new use" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-varenicline-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "of why the EU authorization was cancelled and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Varenicline's EU authorization is cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "The mechanism of action data compiled for this report is not available in structured form, so this description comes from the mechanistic rationale in the prediction data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Champix added as a quotation | Added a sourced section | [Champix — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/champix-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

