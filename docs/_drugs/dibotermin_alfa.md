---
layout: default
title: Dibotermin Alfa
parent: AI Predictions (L5)
nav_order: 190
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Dibotermin Alfa: predicted new indication Esotropia (evidence level L5). Approved use: Single-level lumbar interbody spine fusion in adults with degenerativ…"
monitor_inn: "Dibotermin alfa"
predicted_indications: ["esotropia", "HER2 positive breast carcinoma", "normal breast-like subtype of breast carcinoma", "progesterone-receptor positive breast cancer", "breast tumor luminal A or B", "progesterone-receptor negative breast cancer", "non-syndromic esophageal malformation", "multifocal choroiditis", "atypical coarctation of aorta"]
---

# Dibotermin Alfa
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

## Dibotermin alfa: From Spinal Fusion and Tibial Fracture to Esotropia
{: .text-alpha }

## One-Sentence Summary

Dibotermin alfa (recombinant human BMP-2) was originally authorized in the EU for single-level lumbar interbody spine fusion and acute tibial fractures.
The TxGNN model predicts it may be effective for **esotropia**, but **no clinical trials and no supporting publications** exist for this prediction, so it is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Single-level lumbar interbody spine fusion in adults with degenerative disc disease (after at least 6 months of non-operative treatment); acute tibial fractures in adults, as an adjunct to standard care |
| Predicted New Indication | Esotropia |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dibotermin alfa as: Bone morphogenetic protein receptor type-1A agonist; Activin receptor type-2B agonist; Bone morphogenetic protein receptor type-2 agonist; Bone morphogenetic protein receptor type-1B agonist ([ChEMBL CHEMBL2109171 (dibotermin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109171), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, dibotermin alfa is a recombinant human bone morphogenetic protein-2 (BMP-2). It acts on osteogenic signaling and promotes bone formation, which is the basis of its use in spinal fusion and fracture healing.

Esotropia is an ocular motor alignment disorder (inward deviation of the eye). It has no clear mechanistic link to bone formation. The very high TxGNN score appears to be a TxGNN model (deep learning) artifact rather than a biologically grounded signal, and no clinical or literature evidence supports it.

Other top-ranked predictions are mostly breast carcinoma subtypes (HER2-positive, luminal A/B, progesterone-receptor positive and negative, and normal breast-like). BMP-2 signaling has context-dependent roles in breast cancer biology, such as proliferation, migration and epithelial-mesenchymal transition. A growth-factor agonist could therefore carry a risk of promoting tumor growth, which is a safety concern. Predictions such as esophageal malformation, multifocal choroiditis, atypical coarctation of the aorta and anemia of prematurity have only weak, indirect developmental or physiological links, or none.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for esotropia.

---

## Literature Evidence

Currently no related literature available for esotropia.

One publication was found for a lower-ranked prediction (breast tumor luminal A or B). It is only tangentially relevant:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27441597](https://pubmed.ncbi.nlm.nih.gov/27441597/) | 2016 | Preclinical / in vitro gene expression study | Eur Surg Res | Gene expression responses of human osteoblasts to BMP2 treatment. Up to 33% of patients do not respond to local BMP2 therapy in complex fractures. It contains no breast tumor data. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000408 | Inductos | dibotermin alfa | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-dibotermin_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Inductos (EMA product number EMEA/H/C/000408), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> InductOs is indicated for single-level lumbar interbody spine fusion as a substitute for autogenous bone graft in adults with degenerative disc disease who have had at least 6 months of non-operative treatment for this condition.
> InductOs is indicated for the treatment of acute tibia fractures in adults, as an adjunct to standard care using open fracture reduction and intramedullary unreamed nail fixation.

Source: [Inductos — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/inductos-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000408; product information updated 18/10/2021; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-dibotermin_alfa-1 -->

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The esotropia prediction is supported only by a model score, with no trials, no literature and no plausible mechanism linking an osteogenic protein to an ocular alignment disorder. Most other top predictions involve breast cancer, where a possible tumor-promoting effect of BMP-2 is a safety concern.

<!-- review:begin eu-lic-20261031-dibotermin_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The esotropia prediction is supported only by a model score, with no trials, no literature and no plausible mechanism linking an osteogenic protein to an ocular alignment disorder. The only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-dibotermin_alfa-1 -->

**To proceed, the following is needed:**
- Safety information (warnings, contraindications) from the product information, which is currently missing
- Mechanism of action data
- Any preclinical or clinical evidence linking BMP-2 to esotropia, or a re-evaluation of the prediction against other candidates
- Tumor-promotion risk assessment before any consideration of oncology-related indications

<!-- review:begin eu-lic-20261106-dibotermin_alfa-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Any preclinical or clinical evidence linking BMP-2 to esotropia, or a re-evaluation of the prediction against other candidates / Clarification of why the EU authorization was cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-dibotermin_alfa-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of why the EU authorization was cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2109171 (dibotermin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109171) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Inductos added as a quotation | Added a sourced section | [Inductos — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/inductos-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

