---
layout: default
title: Roxadustat
parent: AI Predictions (L5)
nav_order: 539
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Roxadustat"
predicted_indications: ["dry eye syndrome", "bone Paget disease", "dentinogenesis imperfecta", "squamous cell carcinoma"]
description: "Roxadustat: predicted new indication Dry eye syndrome (evidence level L5). Approved use: Evrenzo is indicated for treatment of adult patients with symptomatic…"
---

# Roxadustat
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Roxadustat: Dry eye syndrome
{: .text-alpha }

## One-Sentence Summary

Roxadustat was originally used to treat symptomatic anaemia associated with chronic kidney disease (CKD).
The TxGNN model predicts it may be effective for **dry eye syndrome**,
but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Evrenzo is indicated for treatment of adult patients with symptomatic anaemia associated with chronic kidney disease (CKD). |
| Predicted New Indication | Dry eye syndrome |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Roxadustat is a hypoxia-inducible factor prolyl hydroxylase (HIF-PH) inhibitor. By blocking these enzymes, it stabilizes HIF-1α and HIF-2α and raises erythropoietin levels, which is how it treats anaemia in CKD. The compiled data list EGLN2 as one of its pharmacological targets. ChEMBL (EMBL-EBI) records the mechanism of action of roxadustat as: Hypoxia-inducible factor prolyl hydroxylase inhibitor ([ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329), CC BY-SA 3.0; accessed 2026-11-19.)

The link between CKD anaemia and dry eye is indirect. HIF activation could plausibly influence corneal epithelial repair, angiogenesis and inflammatory signaling at the ocular surface. However, the direction of the effect is uncertain, because HIF-1α is also linked to ocular surface inflammation. The prediction comes from the TxGNN model alone and has no supporting clinical or literature data.

Other top predictions include bone Paget disease, dental disorders (dentinogenesis imperfecta, dental pulp calcification, dentin dysplasia) and several squamous and breast carcinoma subtypes. For the cancers, HIF stabilization could theoretically promote tumor progression, so they raise a safety concern rather than a therapeutic rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004871 | Evrenzo | roxadustat | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-roxadustat-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Evrenzo (EMA product number EMEA/H/C/004871), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Evrenzo is indicated for treatment of adult patients with symptomatic anaemia associated with chronic kidney disease (CKD).

Source: [Evrenzo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/evrenzo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004871; product information updated 12/05/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-roxadustat-1 -->

## Safety Considerations

- **Drug Interactions**: One pharmacological entry was found, in which roxadustat acts on its target, egl-9 family hypoxia inducible factor 2 (EGLN2). This is its mechanism of action rather than a clinical drug-drug interaction. No interaction severity level is available.
- **Theoretical concern**: HIF stabilization may promote tumor progression, angiogenesis and therapy resistance. This matters especially for the cancer-related predictions, and it could also affect bone turnover.

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The dry eye prediction is supported only by the TxGNN model, with no clinical trials or publications (Evidence Level L5).

<!-- review:begin eu-lic-20261031-roxadustat-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The dry eye prediction is supported only by the TxGNN model, with no clinical trials or publications (Evidence Level L5). The effect direction is uncertain, and the only EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-roxadustat-1 -->

**To proceed, the following is needed:**
- Preclinical evidence (for example, ocular surface or corneal epithelial models) showing a beneficial effect of HIF-PH inhibition on dry eye
- A literature review of HIF-1α/2α roles in ocular surface inflammation
- Detailed mechanism of action data and the SmPC warnings and contraindications
- Assessment of the route of administration, since a topical ocular formulation may be needed rather than the oral systemic form
- A safety assessment of long-term HIF stabilization, particularly regarding tumor promotion

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The effect direction is uncertain, and the only EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data from DrugBank are not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Evrenzo added as a quotation | Added a sourced section | [Evrenzo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/evrenzo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

