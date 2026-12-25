---
layout: default
title: Remdesivir
parent: AI Predictions (L5)
nav_order: 516
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
description: "Remdesivir: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Veklury is indicated for the treatment of coronavirus disease 2019 (C…"
---

# Remdesivir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Remdesivir: Multiple endocrine neoplasia
{: .text-alpha }

## One-Sentence Summary

Remdesivir is an antiviral nucleotide analog originally authorized in the EU for treating COVID-19 in adults and children.
The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
This is a model-only prediction and should be treated as a hypothesis, not as evidence of benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Veklury is indicated for the treatment of coronavirus disease 2019 (COVID 19) in&nbsp;adults and paediatric patients (at least 4 weeks of age and weighing at least 3 kg):&nbsp; with pneumonia requiring supplemental oxygen (low- or high-flow oxygen or other non-invasive ventilation at start of treatm |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9950 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for remdesivir: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), label version 2026-07-29; accessed 2026-11-19.) Based on general knowledge, remdesivir is a nucleotide analog prodrug that inhibits viral RNA-dependent RNA polymerase, and its efficacy in COVID-19 is established.

Multiple endocrine neoplasia is a hereditary tumour syndrome (for example, driven by MEN1 or RET mutations) with no viral driver. No mechanistic link between an antiviral polymerase inhibitor and this condition could be identified. The high TxGNN score (0.9950) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by any trial or publication, so this prediction should be regarded as weak.

For context, other top-ranked predictions are also weakly supported. The only candidate with any literature is HIV infection (a retrovirus using reverse transcriptase, with no HIV efficacy data found). This does not change the assessment for the lead prediction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for multiple endocrine neoplasia.

---

## Literature Evidence

Currently no related literature available for multiple endocrine neoplasia.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005622 | Veklury | remdesivir | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-remdesivir-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Veklury (EMA product number EMEA/H/C/005622), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Veklury is indicated for the treatment of coronavirus disease 2019 (COVID-19) in adults and paediatric patients (at least 4 weeks of age and weighing at least 3 kg):
> • with pneumonia requiring supplemental oxygen (low- or high-flow oxygen or other non- invasive ventilation at start of treatment)
> • who do not require supplemental oxygen and who are at increased risk of progressing to severe COVID-19 (see section 5.1)

Source: [Veklury — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/veklury-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005622; product information updated 01/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-remdesivir-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interactions in total. The 20 shown are all rated Moderate, including:
  - Antibiotics: doxycycline, minocycline, tetracycline, clarithromycin, levofloxacin, vancomycin, kanamycin, neomycin
  - Antidiabetic drugs: acarbose, pioglitazone
  - Antifungals: amphotericin B (including the lipid complex)
  - Other: bupropion, naltrexone, mesalazine, balsalazide, olsalazine, chenodeoxycholic acid, oxandrolone, oxymetholone

Please refer to the SmPC for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score.

<!-- review:begin eu-lic-20261031-remdesivir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests only on a TxGNN model (deep learning) score. There are no clinical trials or publications, no plausible mechanism links an antiviral polymerase inhibitor to a hereditary endocrine tumour syndrome, and the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-remdesivir-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a credible biological rationale for multiple endocrine neoplasia
- Preclinical evidence (for example, cell or animal models of MEN1/RET-driven disease)
- Warnings and contraindications from the SmPC to support safety screening
- Route and dosage-form compatibility assessment for the new indication
- Reassessment of whether other predictions (for example, HIV or CMV infection) merit follow-up, given that none currently shows evidence of efficacy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "There are no clinical trials or publications, no plausible mechanism links an antiviral polymerase inhibitor to a hereditary endocrine tumou" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Veklury added as a quotation | Added a sourced section | [Veklury — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/veklury-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

