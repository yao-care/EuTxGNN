---
layout: default
title: Aprepitant
parent: AI Predictions (L5)
nav_order: 58
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Aprepitant: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Prevention of postoperative nausea and vomiting (PONV) in adults"
monitor_inn: "Aprepitant"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "hypertrichosis (disease)", "pulmonary hypertension", "leprosy", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "kyphoscoliotic heart disease", "syndrome with a Dandy-Walker malformation as major feature", "subarachnoid hemorrhage (disease)", "isolated genetic hair shaft abnormality"]
---

# Aprepitant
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

## Aprepitant: From Postoperative and Chemotherapy-Induced Nausea and Vomiting to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Aprepitant is a substance P/NK1 receptor antagonist, originally used to prevent nausea and vomiting after surgery and during cancer chemotherapy.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the computational score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention of postoperative nausea and vomiting (PONV) in adults; prevention of nausea and vomiting associated with chemotherapy (other strengths and formulations) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Aprepitant blocks the NK1 receptor, the target of substance P. This is the basis of its antiemetic effect. This description relies on its known drug class. According to the Mechanism of Action section of the US FDA-approved prescribing information for aprepitant: "Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK 1 ) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors. Aprepitant has been shown in animal models to inhibit emesis induced by cytotoxic chemotherapeutic agents, such as cisplatin, via central actions." ([DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4), label version 2026-04-01; accessed 2026-11-19.)

The link between the original and predicted indications is weak. Nephrogenic SIAD is caused by gain-of-function mutations in the vasopressin V2 receptor (AVPR2). These act downstream of any effect NK1 signalling might have on neuroendocrine or fluid regulation. The connection is speculative, and no clinical or literature evidence supports it.

The very high TxGNN score (0.9997) is a prediction from the TxGNN model (deep learning). It is not evidence of efficacy and should be treated as a hypothesis only.

Other predicted indications from the TxGNN model (deep learning), including hypertrichosis (0.9991), pulmonary hypertension (0.9990), leprosy (0.9990), subarachnoid haemorrhage (0.9985) and others, also have scores of at least 0.9985. These scores may reflect similarities the model learned between related diseases, not biological evidence. All are at evidence level L5 with a Hold recommendation. Subarachnoid haemorrhage has the most plausible biological rationale, based on preclinical work on substance P/NK1 signalling in blood-brain barrier disruption and cerebral oedema, but it remains hypothetical.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000527 | Emend | aprepitant | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-aprepitant-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Emend (EMA product number EMEA/H/C/000527), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Prevention nausea and vomiting associated with highly and moderately emetogenic cancer chemotherapy in adults and adolescents from the age of 12.
> EMEND 125 mg/80 mg is given as part of combination therapy (see section 4.2).

Source: [Emend — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/emend-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000527; product information updated 24/10/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-aprepitant-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: The TxGNN knowledge graph lists liver failure as a drug-disease contraindication.
- **Drug Interactions**: 100 interactions were found in the DDInter database. Examples:
  - **Major**: fentanyl, alfentanil, acalabrutinib
  - **Moderate**: paclitaxel, abemaciclib, nifedipine, ibuprofen, hydrocortisone, levonorgestrel, fluvoxamine, fosphenytoin, gefitinib, rabeprazole, lidocaine
  - **Minor**: dolutegravir

  Many of these likely reflect aprepitant's metabolism through CYP3A4. Please refer to the SmPC for full details.

Please refer to the SmPC for warnings and precautions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trial or literature support (evidence level L5). The proposed mechanism is speculative, because the cause of nephrogenic SIAD lies downstream of NK1 signalling.

<!-- review:begin eu-lic-20261106-aprepitant-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The proposed mechanism is speculative, because the cause of nephrogenic SIAD lies downstream of NK1 signalling. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-aprepitant-1 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data for aprepitant
- Preclinical or mechanistic studies testing whether NK1 antagonism affects V2 receptor-mediated water handling
- Label warnings and contraindications from the current SmPC, to allow safety screening
- Clarification of available dosage forms
- Comparison with other predicted indications, such as subarachnoid haemorrhage, where the biological rationale is more plausible

<!-- review:begin eu-lic-20261106-aprepitant-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and available dosage forms" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-aprepitant-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description relies on its known drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Emend added as a quotation | Added a sourced section | [Emend — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/emend-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

