---
layout: default
title: Fostamatinib
parent: AI Predictions (L5)
nav_order: 273
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Fostamatinib: predicted new indication Autosomal thrombocytopenia with normal platelets (evidence level L5). Approved use: Chronic immune thrombocytopenia (ITP) in adult patients who are refra…"
monitor_inn: "Fostamatinib"
predicted_indications: ["autosomal thrombocytopenia with normal platelets", "non-syndromic esophageal malformation"]
---

# Fostamatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Fostamatinib: From Chronic Immune Thrombocytopenia to Autosomal Thrombocytopenia with Normal Platelets
{: .text-alpha }

## One-Sentence Summary

Fostamatinib is a SYK (spleen tyrosine kinase) inhibitor originally used to treat chronic immune thrombocytopenia (ITP) in adults who are refractory to other treatments.
The TxGNN model predicts it may be effective for **autosomal thrombocytopenia with normal platelets**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic immune thrombocytopenia (ITP) in adult patients who are refractory to other treatments |
| Predicted New Indication | Autosomal thrombocytopenia with normal platelets |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Fostamatinib is a SYK inhibitor; its active metabolite is R406. In chronic ITP, it reduces antibody-mediated destruction of platelets by macrophages. This description relies on the known pharmacology of the drug. According to the Mechanism of Action section of the US FDA-approved prescribing information for fostamatinib: "Fostamatinib is a tyrosine kinase inhibitor with demonstrated activity against spleen tyrosine kinase (SYK). The major metabolite of fostamatinib, R406, inhibits signal transduction of Fc-activating receptors and B-cell receptor." ([DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c), label version 2025-11-05; accessed 2026-11-19.)

The new indication is a thrombocytopenia, so the model's high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. However, inherited thrombocytopenias are caused by genetic defects in platelet production, not by immune-mediated platelet destruction. SYK inhibition therefore has no clear mechanistic rationale here, and the prediction should be treated as a hypothesis only.

Another top-ranked prediction shows the same pattern. Non-syndromic esophageal malformation has no plausible mechanistic link and looks like a TxGNN model (deep learning) artifact. It has no trials, and the few publications retrieved are general kinase-inhibitor reviews or preclinical esophageal cancer studies, not studies of fostamatinib.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top-ranked prediction (autosomal thrombocytopenia with normal platelets), currently no related literature is available.

Publications retrieved for lower-ranked predictions are only indirectly relevant:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30877063](https://pubmed.ncbi.nlm.nih.gov/30877063/) | 2019 | Review | Pharmacological Research | Properties of FDA-approved small-molecule protein kinase inhibitors (glaucoma prediction); does not study fostamatinib in glaucoma |
| [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/) | 2020 | Review | Pharmacological Research | 2020 update on FDA-approved kinase inhibitors (glaucoma prediction); no fostamatinib-specific glaucoma data |
| [38096958](https://pubmed.ncbi.nlm.nih.gov/38096958/) | 2024 | Review | Pharmacological Research | US cost of FDA-approved kinase inhibitors (glaucoma prediction); no clinical evidence for this indication |
| [37734435](https://pubmed.ncbi.nlm.nih.gov/37734435/) | 2023 | Preclinical proteomics study | Life Sciences | Proteomics and phosphoproteomics of esophageal cancer cells with different invasive abilities (esophageal disease prediction) |
| [29930979](https://pubmed.ncbi.nlm.nih.gov/29930979/) | 2018 | Preclinical siRNA screen | Cellular and Molecular Gastroenterology and Hepatology | siRNA screen identifying a druggable immune signature driving esophageal adenocarcinoma cell growth (esophageal disease prediction) |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005012 | Tavlesse | Fostamatinib disodium | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-fostamatinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tavlesse (EMA product number EMEA/H/C/005012), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> TAVLESSE is indicated for the treatment of chronic immune thrombocytopenia (ITP) in adult patients who are refractory to other treatments (see section 5.1).

Source: [Tavlesse — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tavlesse-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005012; product information updated 02/12/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-fostamatinib-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening completed and returned 100 interacting drugs; the 20 listed in the compiled data are mostly Moderate severity.
  - **Major**: Clarithromycin.
  - **Moderate (examples)**: proton pump inhibitors and acid reducers (rabeprazole, omeprazole, dexlansoprazole, cimetidine); corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone); antiemetics (aprepitant, dolasetron); antidiabetic drugs (empagliflozin, pioglitazone); and others (alosetron, alvimopan, dronabinol, eliglustat, loperamide, morphine).

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials or relevant literature (Evidence Level L5). Inherited thrombocytopenia is not driven by the immune-mediated platelet destruction that SYK inhibition addresses, so there is no clear mechanistic support.

<!-- review:begin eu-lic-20261106-fostamatinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Inherited thrombocytopenia is not driven by the immune-mediated platelet destruction that SYK inhibition addresses, so there is no clear mechanistic support. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-fostamatinib-1 -->

**To proceed, the following is needed:**
- Detailed mechanism-of-action data and a plausible biological rationale linking SYK inhibition to the genetic defects in platelet production
- Preclinical or clinical evidence in this indication
- Warnings and contraindications from the EU product information, which are required before any safety screening
- A review of the interaction profile, especially the Major interaction with clarithromycin, for the intended patient population

<!-- review:begin eu-lic-20261106-fostamatinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Warnings and contraindications from the EU product information, which are required before any safety screening / Clarification of why the EU authorization was cancelled and what that means for availability" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-fostamatinib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of why the EU authorization was cancelled and what that means for availability" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Detailed mechanism-of-action data was not available in the data compiled for this report, so this description relies on the known pharmacology of the drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tavlesse added as a quotation | Added a sourced section | [Tavlesse — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tavlesse-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

