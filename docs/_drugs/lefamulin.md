---
layout: default
title: Lefamulin
parent: AI Predictions (L5)
nav_order: 359
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Lefamulin: predicted new indication Leishmaniasis, diffuse cutaneous (evidence level L5). Approved use: Community-acquired pneumonia (CAP) in adults…"
monitor_inn: "Lefamulin"
predicted_indications: ["leishmaniasis, diffuse cutaneous", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
---

# Lefamulin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Lefamulin: From Community-Acquired Pneumonia to Leishmaniasis, Diffuse Cutaneous
{: .text-alpha }

## One-Sentence Summary

Lefamulin is a pleuromutilin antibacterial, originally used to treat community-acquired pneumonia (CAP) in adults.
The TxGNN model predicts it may be effective for **diffuse cutaneous leishmaniasis**,
but currently **0 clinical trials** and **0 publications** support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Community-acquired pneumonia (CAP) in adults, when commonly recommended antibacterials are considered inappropriate or have failed |
| Predicted New Indication | Leishmaniasis, diffuse cutaneous |
| TxGNN Prediction Score | 0.9924 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lefamulin as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacological knowledge, lefamulin is a pleuromutilin antibacterial that inhibits bacterial protein synthesis by binding the peptidyl transferase center of the 50S ribosomal subunit. Its efficacy has been established in community-acquired pneumonia, a bacterial infection.

The link to the predicted indication is weak. Leishmania is a eukaryotic protozoan parasite, and there is no established mechanistic basis for a bacterial ribosome inhibitor to act on it. The high score (0.9924) is a computational prediction only, with no supporting laboratory, animal or clinical data. The two diseases are both infections, which may partly explain the model output, but this is not evidence of activity.

The other top-ranked predictions (such as polyclonal hyperviscosity syndrome, hyperamylasemia, congenital analbuminemia and monoclonal gammopathy) also lack a plausible mechanistic link. This suggests the model's high scores for this drug may reflect TxGNN model (deep learning) artifacts rather than biological rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-lefamulin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Xenleta (EMA product number EMEA/H/C/005048), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Xenleta is indicated for the treatment of community-acquired pneumonia (CAP) in adults when it is considered inappropriate to use antibacterial agents that are commonly recommended for the initial treatment of CAP or when these have failed (see section 5.1).
> Consideration should be given to official guidance on the appropriate use of antibacterial agents.

Source: [Xenleta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xenleta-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005048; product information updated 27/05/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-lefamulin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 potential interactions, mostly of Moderate severity. Those with a **Major** level among the entries reviewed are:
  - Dexamethasone
  - Clarithromycin
  - Dolasetron

  Moderate interactions include proton pump inhibitors (omeprazole, rabeprazole, dexlansoprazole), H2 blockers (famotidine, cimetidine), corticosteroids (hydrocortisone, triamcinolone, betamethasone, budesonide), aprepitant, pioglitazone, saxagliptin, loperamide, and several laxatives.

For warnings and contraindications, please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (Evidence Level L5). There are no clinical trials or publications, and there is no plausible mechanism linking a bacterial ribosome inhibitor to a protozoan disease.

<!-- review:begin eu-lic-20261106-lefamulin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications, and there is no plausible mechanism linking a bacterial ribosome inhibitor to a protozoan disease. The product's only EU authorization has also been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-lefamulin-1 -->

**To proceed, the following is needed:**
- In vitro activity data of lefamulin against Leishmania species
- Preclinical (animal model) evidence of efficacy in cutaneous leishmaniasis
- Mechanism of action data to support a plausible biological link
- Warnings and contraindications from the SmPC, which were not available for this report
- Clarification of the regulatory and supply situation

<!-- review:begin eu-lic-20261106-lefamulin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the regulatory and supply situation, given the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-lefamulin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's only EU authorization has also been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Xenleta added as a quotation | Added a sourced section | [Xenleta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xenleta-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

