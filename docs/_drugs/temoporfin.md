---
layout: default
title: Temoporfin
parent: AI Predictions (L5)
nav_order: 596
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Temoporfin: predicted new indication Nasopharyngeal teratoma (evidence level L5). Approved use: Palliative treatment of patients with advanced head and neck squamous…"
monitor_inn: "Temoporfin"
predicted_indications: ["nasopharyngeal teratoma", "odontogenic cyst", "pre-malignant neoplasm", "epiglottis neoplasm", "tumor of testis and paratestis", "cystic neoplasm", "benign neoplasm of floor of mouth", "benign neoplasm of tongue", "benign neoplasm of hypopharynx", "cervical neuroblastoma"]
---

# Temoporfin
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

## Temoporfin: From Advanced Head and Neck Squamous Cell Carcinoma to Nasopharyngeal Teratoma
{: .text-alpha }

## One-Sentence Summary

Temoporfin (Foscan) is a photosensitizer used in photodynamic therapy, originally authorized in the EU for palliative treatment of advanced head and neck squamous cell carcinoma.
The TxGNN model predicts it may be effective for **nasopharyngeal teratoma**, but **no clinical trials and no publications** currently support this specific prediction (evidence level L5, model prediction only).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Palliative treatment of patients with advanced head and neck squamous cell carcinoma failing prior therapies and unsuitable for radiotherapy, surgery or systemic chemotherapy |
| Predicted New Indication | Nasopharyngeal teratoma |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of temoporfin as: Photosensitizer ([ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, temoporfin is a photosensitizer used in photodynamic therapy (PDT). Its efficacy in head and neck squamous cell carcinoma led to its EU authorization, and mechanistically it may act through light-activated local destruction of tumour tissue.

The link to nasopharyngeal teratoma is weak. The nasopharynx is anatomically close to the head and neck region of the approved indication, and PDT acts locally on tumours. However, teratomas are germ-cell tumours with a histology distinct from squamous cell carcinoma, and no supporting data were compiled. The high score (0.9978) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the top 10 list (all also without direct clinical trial support) are:

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Odontogenic cyst | 0.9977 | L5 | Benign, usually cured by surgery; weak risk-benefit case |
| 3 | Pre-malignant neoplasm | 0.9977 | L5 | PDT is plausible for premalignant upper aerodigestive lesions, but the category is broad |
| 4 | Epiglottis neoplasm | 0.9976 | L5 | Closest fit to the original indication, but needs site-specific data |
| 5 | Tumor of testis and paratestis | 0.9976 | L5 | No anatomical or clinical rationale; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |
| 6 | Cystic neoplasm | 0.9976 | L5 | One indirect cohort publication |
| 7 | Benign neoplasm of floor of mouth | 0.9976 | L5 | Accessible to light, but photosensitivity is unfavorable for benign disease |
| 8 | Benign neoplasm of tongue | 0.9976 | L5 | One indirect cohort publication in malignant disease |
| 9 | Benign neoplasm of hypopharynx | 0.9976 | L5 | General regional rationale only |
| 10 | Cervical neuroblastoma | 0.9976 | L5 | Distinct biology; pediatric safety concern |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top-ranked prediction (nasopharyngeal teratoma), currently no related literature is available.

Two publications were found for lower-ranked predictions. They offer only indirect support for PDT in the head and neck region:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26179387](https://pubmed.ncbi.nlm.nih.gov/26179387/) | 2015 | Cohort | World J Surg Oncol | Preliminary experience with postoperative temoporfin-mediated PDT as adjuvant treatment after robot-assisted salvage surgery for recurrent squamous cell carcinoma of the base of tongue (linked to the benign neoplasm of tongue prediction) |
| [26072296](https://pubmed.ncbi.nlm.nih.gov/26072296/) | 2015 | Cohort | Photodiagn Photodyn Ther | Feasibility of PDT as adjuvant to surgery in recurrent malignant tumors of the paranasal sinuses (linked to the cystic neoplasm prediction) |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000318 | Foscan | temoporfin | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-temoporfin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Foscan (EMA product number EMEA/H/C/000318), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Foscan is indicated for the palliative treatment of patients with advanced head and neck squamous cell carcinoma failing prior therapies and unsuitable for radiotherapy, surgery or systemic chemotherapy.

Source: [Foscan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/foscan-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000318; product information updated 12/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-temoporfin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Photosensitizer for photodynamic therapy (light-activated cytotoxicity); not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

Please refer to the SmPC for safety information. No drug interaction records were found in the data compiled for this report. The prolonged photosensitivity typical of photosensitizers has been noted as a risk-benefit concern, particularly for benign conditions and pediatric patients, but it has not been verified against label text here.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for nasopharyngeal teratoma rests on a model score alone, with no trials or publications.

<!-- review:begin eu-lic-20261031-temoporfin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for nasopharyngeal teratoma rests on a model score alone, with no trials or publications. The only EU authorization is cancelled, and warnings and contraindications from the label could not be obtained, so safety screening cannot proceed." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-temoporfin-1 -->

**To proceed, the following is needed:**
- Safety information (warnings and contraindications) from the EMA product information
- Mechanism of action data, for example from DrugBank
- Site-specific preclinical or clinical evidence for the predicted indication (the epiglottis neoplasm and pre-malignant neoplasm predictions may be better-aligned candidates to examine first)
- A route and light-delivery feasibility assessment

<!-- review:begin eu-lic-20261106-temoporfin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Site-specific preclinical or clinical evidence for the predicted indication (the epiglottis neoplasm and pre-malignant neoplasm predictions may be better-aligned candidates to examine first) / Confirmation of why the EU authorization was cancelled and whether any formulation remains available" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-temoporfin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled, and warnings and contraindications from the label could not be obtained, so safety screening cannot " | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Confirmation of why the EU authorization was cancelled and whether any formulation remains available" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Foscan added as a quotation | Added a sourced section | [Foscan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/foscan-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

