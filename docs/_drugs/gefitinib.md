---
layout: default
title: Gefitinib
parent: AI Predictions (L5)
nav_order: 280
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Gefitinib: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Locally advanced or metastatic NSCLC with activating EGFR tyrosine ki…"
monitor_inn: "Gefitinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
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

## Gefitinib: From EGFR-Mutant Non-Small-Cell Lung Cancer to fibromatosis, gingival
{: .text-alpha }

## One-Sentence Summary

Gefitinib is an EGFR tyrosine kinase inhibitor, originally used for locally advanced or metastatic non-small-cell lung cancer (NSCLC) with activating EGFR mutations.
The TxGNN model predicts it may be effective for **gingival fibromatosis**, but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Locally advanced or metastatic NSCLC with activating EGFR tyrosine kinase mutations |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for gefitinib: "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), label version 2023-02-28; accessed 2026-11-19.) Gefitinib is known as an EGFR tyrosine kinase inhibitor, and its efficacy in EGFR-mutant NSCLC is established. Whether this extends to gingival fibromatosis is unproven.

One possible link is that EGFR/ErbB signalling drives fibroblast proliferation, which could be relevant to a fibroproliferative gum condition. This is speculative and not supported by any trial or publication in the data. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are similarly unsupported, and several have no plausible EGFR mechanism. For example, the VCP-related inclusion body myopathy with Paget disease looks like a network artifact. Predictions that involve lung tumours (such as lung hilum carcinoma and pulmonary sulcus neoplasm) mainly reflect the already-approved lung cancer setting rather than a genuinely new indication.

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis.

## Literature Evidence

Currently no related literature available for gingival fibromatosis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001016 | Iressa | gefitinib | Valid |
| EMEA/H/C/004826 | Gefitinib Mylan | gefitinib | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-gefitinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Iressa (EMA product number EMEA/H/C/001016), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> IRESSA is indicated as monotherapy for the treatment of adult patients with locally advanced or metastatic non-small cell lung cancer (NSCLC) with activating mutations of EGFR-TK (see section 4.4).

Source: [Iressa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/iressa-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001016; product information updated 19/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-gefitinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (EGFR tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC; liver function and respiratory symptoms are relevant given the associations below |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Disease associations from the knowledge graph (not label text)**: liver disease, gallbladder disease, interstitial lung disease, pulmonary fibrosis and postinflammatory pulmonary fibrosis are linked to gefitinib as contraindication-type edges. Published case reports in the compiled literature also describe gefitinib-induced pneumonitis and interstitial lung disease.
- **Drug Interactions**: 100 interactions were found. Most of those listed are Moderate severity. Main ones include:
  - Acid-suppressing agents: famotidine, ranitidine, cimetidine, nizatidine, omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole, rabeprazole
  - CYP-related agents: clarithromycin, miconazole, clotrimazole, aprepitant, dexamethasone
  - Others: naltrexone, troglitazone
  - Unknown severity: calcitriol, glimepiride

Official warnings and contraindications from the product information were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is model-only (L5), with no trials or literature for gingival fibromatosis. The mechanistic link is speculative.

<!-- review:begin eu-lic-20261031-gefitinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanistic link is speculative. The only EU authorization is cancelled, and the safety data compiled are incomplete." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-gefitinib-1 -->

**To proceed, the following is needed:**
- Any preclinical or clinical evidence on EGFR inhibition in gingival fibromatosis or related fibroproliferative conditions
- Mechanism of action data for gefitinib and a review of how it would apply to this disease
- Official SmPC warnings and contraindications, including the interstitial lung disease and liver risks
- A benefit-risk assessment for a non-oncology population, since gefitinib is a cancer drug with notable skin and lung toxicity
- Clarification of the regulatory status

<!-- review:begin eu-lic-20261106-gefitinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the regulatory status, given the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-gefitinib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled, and the safety data compiled are incomplete" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Iressa added as a quotation | Added a sourced section | [Iressa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/iressa-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

