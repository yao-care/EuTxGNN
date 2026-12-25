---
layout: default
title: Cetuximab
parent: AI Predictions (L5)
nav_order: 144
evidence_level: L5
indication_count: 10
monitor_inn: "Cetuximab"
predicted_indications: ["chondroid hamartoma", "ductal or ductular proliferation", "non-seminomatous lesion", "bronchial adenomas/carcinoids childhood", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "cystic neoplasm", "epiglottis neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-12-25
description: "Cetuximab: predicted new indication Chondroid hamartoma (evidence level L5). Approved use: EGFR-expressing, RAS wild-type metastatic colorectal cancer"
---

# Cetuximab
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

## Cetuximab: From EGFR-Expressing Metastatic Colorectal Cancer and Head and Neck Squamous Cell Cancer to Chondroid Hamartoma
{: .text-alpha }

## One-Sentence Summary

Cetuximab is an anti-EGFR antibody, originally used for RAS wild-type metastatic colorectal cancer and squamous cell cancer of the head and neck.
The TxGNN model predicts it may be effective for **chondroid hamartoma**, a benign lesion.
At present there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | EGFR-expressing, RAS wild-type metastatic colorectal cancer; squamous cell cancer of the head and neck |
| Predicted New Indication | Chondroid hamartoma |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cetuximab: "The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha." ([DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9), label version 2026-04-16; accessed 2026-11-19.) Pharmacology records identify cetuximab as an antibody directed against the epidermal growth factor receptor (EGFR). Its efficacy in EGFR-expressing colorectal and head and neck squamous cell cancers is established.

Chondroid hamartoma is a benign lesion, and no direct mechanistic link between EGFR blockade and this condition has been established. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No trials or literature were retrieved to show that blocking EGFR is relevant to this benign lesion. The prediction should therefore be treated as a hypothesis, not as supported evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000558 | Erbitux | cetuximab | Valid |

<!-- licenses:end -->

The same authorisation also covers squamous cell cancer of the head and neck: in combination with radiation therapy for locally advanced disease, and with platinum-based chemotherapy for recurrent and/or metastatic disease.

<!-- review:begin eu-lsmpc-20261225-cetuximab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Erbitux (EMA product number EMEA/H/C/000558), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Erbitux is indicated for the treatment of patients with epidermal growth factor receptor (EGFR)- expressing, RAS wild-type metastatic colorectal cancer
> • in combination with irinotecan-based chemotherapy,

Source: [Erbitux — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/erbitux-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000558; product information updated 15/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cetuximab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-EGFR monoclonal antibody) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 19 interactions were recorded in the DDInter database, 2 rated Major and 17 rated Moderate.
  - **Major**: aminolevulinic acid and thalidomide.
  - **Moderate (selected)**:
    - Proton pump inhibitors: omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole and rabeprazole.
    - Chemotherapy: fluorouracil, capecitabine, cisplatin, carboplatin and oxaliplatin.
    - Others: idelalisib, omacetaxine mepesuccinate, methoxsalen, verteporfin, and topical aminolevulinic acid products.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for chondroid hamartoma has no supporting trials or publications, so the evidence level is L5. No rationale links EGFR blockade to a benign lesion, and the safety profile of a long-term cancer antibody would have to be justified for a non-malignant condition.

**To proceed, the following is needed:**
- Any preclinical or clinical evidence that EGFR signalling drives chondroid hamartoma.
- Mechanism-of-action data and SmPC warnings and contraindications, to complete the safety screening.
- A review of lower-ranked predictions in the same list that have more evidence, such as cystic neoplasm and pre-malignant neoplasm. The pre-malignant neoplasm entry includes a completed Phase 2 trial of cetuximab in premalignant upper aerodigestive tract lesions (NCT00524017). These are separate candidates and would need their own evaluation.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Erbitux added as a quotation | Added a sourced section | [Erbitux — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/erbitux-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

