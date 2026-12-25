---
layout: default
title: Pembrolizumab
parent: AI Predictions (L5)
nav_order: 477
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pembrolizumab: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Advanced (unresectable or metastatic) melanoma…"
monitor_inn: "Pembrolizumab"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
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

## Pembrolizumab: From Melanoma to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Pembrolizumab is a PD-1 immune checkpoint inhibitor, originally authorised for melanoma and many other cancers.
The TxGNN model predicts it may be effective for **gingival fibromatosis**,
but **0 clinical trials** and **0 publications** currently support this direction. It is a model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Advanced (unresectable or metastatic) melanoma, plus adjuvant melanoma and many other cancers (NSCLC, urothelial, head and neck, renal, colorectal MSI-H/dMMR, and others) |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pembrolizumab: "Binding of the PD-1 ligands, PD-L1 and PD-L2, to the PD-1 receptor found on T cells, inhibits T cell proliferation and cytokine production. Upregulation of PD-1 ligands occurs in some tumors and signaling through this pathway can contribute to inhibition of active T-cell immune surveillance of tumors. […] Pembrolizumab is a monoclonal antibody that binds to the PD-1 receptor and blocks its interaction with PD-L1 and PD-L2, releasing PD-1 pathway-mediated inhibition of the immune response, including the anti-tumor immune response." ([DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287), label version 2026-10-16; accessed 2026-11-19.) Pharmacology data show that pembrolizumab is an antibody that targets PD-1 (programmed cell death 1, PDCD1). Blocking PD-1 releases the brake on T cells so they can attack tumours that evade the immune system. Its efficacy in melanoma and other cancers is well established.

The link to gingival fibromatosis is weak. Gingival fibromatosis is a benign, often hereditary fibrotic condition, and no PD-1/PD-L1 involvement has been described. The high TxGNN score (0.994) is a model output only, with no supporting trials or literature. The score probably reflects network-level associations rather than a real biological rationale. The mechanistic link is therefore unproven, and the similarity to the original indication has not been assessed.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003820 | Keytruda | pembrolizumab | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-pembrolizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Keytruda (EMA product number EMEA/H/C/003820), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Melanoma
> KEYTRUDA as monotherapy is indicated for the treatment of adults and adolescents aged 12 years and older with advanced (unresectable or metastatic) melanoma.

Source: [Keytruda — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/keytruda-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003820; product information updated 17/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pembrolizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (anti-PD-1 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions** (13 interactions recorded in total):
  - **Major**: lenalidomide, pomalidomide, thalidomide.
  - **Moderate**: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone, deflazacort).
  - Pharmacology data also list PD-1 (CD279) as the drug's target.

Please refer to the SmPC for warnings and contraindications. Label-based safety data could not be retrieved for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No clinical trials or publications address gingival fibromatosis, and no biological link to PD-1 blockade is known. Pembrolizumab is also an immune-activating cancer drug with significant immune-related toxicity, which is hard to justify for a benign condition.

<!-- review:begin eu-lic-20261106-pembrolizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Pembrolizumab is also an immune-activating cancer drug with significant immune-related toxicity, which is hard to justify for a benign condition. The only EU authorisation on record is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pembrolizumab-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence that PD-1/PD-L1 signalling plays a role in gingival fibromatosis (for example, tissue expression studies or preclinical models)
- Detailed mechanism of action data
- Label-based safety information (warnings and contraindications) from the SmPC, with a benefit-risk assessment for a benign indication
- Clarification of the current EU authorisation status and the available formulations
- If resources are limited, prioritise other predictions for this drug that have at least some indirect clinical data, such as lung germ cell tumor (L3), over this one

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorisation on record is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Keytruda added as a quotation | Added a sourced section | [Keytruda — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/keytruda-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

