---
layout: default
title: Brigatinib
parent: AI Predictions (L5)
nav_order: 105
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Brigatinib: predicted new indication fibromatosis, gingival (evidence level L5). Approved use: ALK-positive advanced NSCLC (first-line, and after prior crizotinib)"
monitor_inn: "Brigatinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "pulmonary sulcus neoplasm", "lung germ cell tumor", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Brigatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Brigatinib: From ALK-Positive Non-Small Cell Lung Cancer to fibromatosis, gingival
{: .text-alpha }

## One-Sentence Summary

Brigatinib is a kinase inhibitor originally used to treat ALK-positive advanced non-small cell lung cancer (NSCLC).
The TxGNN model predicts it may be effective for **gingival fibromatosis**, but **no clinical trials and no publications** support this prediction, which is purely computational.
The most relevant repurposing signal in the data compiled for this report is for **NF2-related schwannomatosis**, which surfaced under a different predicted term (see below).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | ALK-positive advanced NSCLC (first-line, and after prior crizotinib) |
| Predicted New Indication | Gingival fibromatosis |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for brigatinib: "Brigatinib is a tyrosine kinase inhibitor (TKI) with in vitro activity at clinically achievable concentrations against multiple kinases including ALK, ROS1, insulin-like growth factor-1 receptor (IGF-1R), and FLT-3 as well as EGFR deletion and point mutations. Brigatinib inhibited autophosphorylation of ALK and ALK-mediated phosphorylation of the downstream signaling proteins STAT3, AKT, ERK1/2, and S6 in in vitro and in vivo assays." ([DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db), label version 2026-01-12; accessed 2026-11-19.) Brigatinib is known to be a multi-target tyrosine kinase inhibitor acting on ALK, EGFR and ROS1. Its efficacy in ALK-positive NSCLC is well established through the Phase 3 ALTA-1L trial.

For gingival fibromatosis, no mechanistic link could be identified. No established kinase-driven pathway connects brigatinib's targets to this condition. The high TxGNN score (0.9989) is therefore a statistical output of the model and is not backed by biological or clinical evidence. Other top-ranked predictions (fibroma of lung, lung hamartoma, junctional epidermolysis bullosa, and others) show the same pattern: no trials, no literature, and no plausible mechanism.

Two other predictions are worth noting:
- **Lung hilum carcinoma and pulmonary sulcus neoplasm** are lung cancers. ALK-positive cases could theoretically respond, but this is an extrapolation from the approved indication, not repurposing evidence.
- **NF2-related schwannomatosis** is the strongest repurposing signal. It appeared in the literature mapped to the rank-10 predicted term (a syndrome with an unrelated name, which appears to be a mapping artifact). Preclinical work shows brigatinib shrinks NF2-deficient meningioma and schwannoma through inhibition of multiple tyrosine kinases, but not ALK. A clinical report in *The New England Journal of Medicine* (2024) describes its use in patients with progressive tumors. This evidence is small and non-randomized (L3) and applies to NF2-related schwannomatosis, not to the named syndrome.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis.

---

## Literature Evidence

Currently no related literature available for gingival fibromatosis.

For reference, the literature that surfaced under other predicted terms is summarized below. It is **not** evidence for the headline prediction.

<!-- review:begin eu-lic-20261106-brigatinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The authorization status is **cancelled**." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-brigatinib-2 -->

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38904277](https://pubmed.ncbi.nlm.nih.gov/38904277/) | 2024 | Cohort/Case series | N Engl J Med | Brigatinib in NF2-related schwannomatosis with progressive tumors |
| [34264955](https://pubmed.ncbi.nlm.nih.gov/34264955/) | 2021 | Preclinical | PLoS One | Tumor shrinkage in NF2-deficient meningioma and schwannoma via multiple tyrosine kinases, not ALK |
| [30280657](https://pubmed.ncbi.nlm.nih.gov/30280657/) | 2018 | RCT | N Engl J Med | ALTA-1L: brigatinib vs crizotinib in ALK-positive NSCLC (original indication) |
| [34537440](https://pubmed.ncbi.nlm.nih.gov/34537440/) | 2021 | RCT | J Thorac Oncol | Final ALTA-1L results, superior progression-free survival vs crizotinib (original indication) |
| [34371380](https://pubmed.ncbi.nlm.nih.gov/34371380/) | 2021 | Case report | ESMO Open | Sustained response in metastatic pheochromocytoma with ALK mutation |
| [39395329](https://pubmed.ncbi.nlm.nih.gov/39395329/) | 2024 | Case report | Respir Investig | Response in lung large cell neuroendocrine carcinoma with EML4-ALK fusion |
| [27049722](https://pubmed.ncbi.nlm.nih.gov/27049722/) | 2016 | Preclinical | Oncotarget | Activity in ALK-positive neuroblastoma cells, Drosophila and mice |
| [34987411](https://pubmed.ncbi.nlm.nih.gov/34987411/) | 2021 | Case report | Front Pharmacol | Fatal tumour lysis syndrome induced by brigatinib in lung adenocarcinoma |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004248 | Alunbrig | brigatinib | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-brigatinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Alunbrig (EMA product number EMEA/H/C/004248), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Alunbrig is indicated as monotherapy for the treatment of adult patients with anaplastic lymphoma kinase (ALK)-positive advanced non-small cell lung cancer (NSCLC) previously not treated with an ALK inhibitor.
> Alunbrig is indicated as monotherapy for the treatment of adult patients with ALK-positive advanced NSCLC previously treated with crizotinib.

Source: [Alunbrig — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/alunbrig-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004248; product information updated 25/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-brigatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Key Warnings**: A published case report describes fatal tumour lysis syndrome with brigatinib in a patient with lung adenocarcinoma treated with sequential ALK inhibitors (PMID 34987411). A pharmacovigilance analysis of cardiac toxicities with targeted NSCLC therapies has also been published (PMID 34418561).
- **Drug Interactions**: 100 interactions were found in the interaction database. Major-level interactions include:
  - Aprepitant
  - Dexamethasone
  - Clarithromycin

  Moderate-level interactions include acid-suppressing drugs (famotidine, ranitidine, rabeprazole, cimetidine), antidiabetic agents (metformin, pioglitazone, alogliptin, canagliflozin, dapagliflozin), loperamide, morphine, cisapride and clotrimazole.

Please refer to the SmPC for the full safety information, including contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction for gingival fibromatosis rests only on a model score, with no trials, no literature and no plausible mechanism.
- The NF2-related schwannomatosis signal is more promising but is small, non-randomized, and tied to a mismatched disease label.

<!-- review:begin eu-lic-20261106-brigatinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for gingival fibromatosis rests only on a model score, with no trials, no literature and no plausible mechanism. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-brigatinib-1 -->

**To proceed, the following is needed:**
- Remap the disease label to NF2-related schwannomatosis and reassess the evidence level for that indication.
- Obtain detailed mechanism of action data (MOA).
- Retrieve warnings and contraindications from the SmPC, which is currently missing and blocks safety screening.
- Clarify the availability of the drug in the EU.
- Define a safety monitoring plan, including tumour lysis syndrome and cardiac risks.

<!-- review:begin eu-lic-20261106-brigatinib-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarify the reason for the cancelled EU authorization and the availability of the drug in the EU." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-brigatinib-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The authorization status is **cancelled**" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the reason for the cancelled EU authorization and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Alunbrig added as a quotation | Added a sourced section | [Alunbrig — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/alunbrig-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

