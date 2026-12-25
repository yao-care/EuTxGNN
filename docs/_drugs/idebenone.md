---
layout: default
title: Idebenone
parent: AI Predictions (L5)
nav_order: 309
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Idebenone: predicted new indication Hepatic porphyria (evidence level L5). Approved use: Treatment of visual impairment in adolescent and adult patients with…"
monitor_inn: "Idebenone"
predicted_indications: ["hepatic porphyria", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "hepatopulmonary syndrome", "immune-mediated necrotizing myopathy", "osteogenesis imperfecta-retinopathy-seizures-intellectual disability syndrome", "antisynthetase syndrome", "focal myositis"]
---

# Idebenone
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

## Idebenone: From Leber's Hereditary Optic Neuropathy to Hepatic Porphyria
{: .text-alpha }

## One-Sentence Summary

Idebenone was originally used to treat visual impairment in Leber's Hereditary Optic Neuropathy (LHON).
The TxGNN model predicts it may be effective for **hepatic porphyria**,
but **no clinical trials and no publications** currently support this prediction. It is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of visual impairment in adolescent and adult patients with Leber's Hereditary Optic Neuropathy (LHON) |
| Predicted New Indication | Hepatic porphyria |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of idebenone as: Antioxidant and mitochondrial electron carrier ([ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, idebenone is a short-chain benzoquinone analog of coenzyme Q10 with antioxidant and mitochondrial electron-transport activity. Its efficacy in LHON, a mitochondrial optic neuropathy, has led to its authorization for that condition.

A speculative link to hepatic porphyria is that oxidative stress and mitochondrial dysfunction may contribute to liver injury in porphyria, and an antioxidant might counter this. No supporting data were available for this report, and the relationship between LHON and hepatic porphyria is not established. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are also computational only. They include hepatopulmonary syndrome, primitive portal vein thrombosis, idiopathic copper-associated cirrhosis, hepatoportal sclerosis, early-onset familial noncirrhotic portal hypertension, immune-mediated necrotizing myopathy, osteogenesis imperfecta-retinopathy-seizures-intellectual disability syndrome, antisynthetase syndrome, and focal myositis. All are classed L5 with a Hold recommendation. Several, especially the portal vein and portal hypertension conditions, have no plausible direct mechanistic link to idebenone.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003834 | Raxone | idebenone | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-idebenone-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Raxone (EMA product number EMEA/H/C/003834), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Raxone is indicated for the treatment of visual impairment in adolescent and adult patients with Leber’s Hereditary Optic Neuropathy (LHON) (see section 5.1).

Source: [Raxone — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/raxone-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003834; product information updated 20/08/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-idebenone-1 -->

## Safety Considerations

Please refer to the SmPC for safety information. No warnings, contraindications, or drug interaction data were available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no literature, and no established mechanism.

<!-- review:begin eu-lic-20261031-idebenone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests only on a model score, with no clinical trials, no literature, and no established mechanism. The only EU authorization (Raxone) is cancelled, and safety data could not be retrieved, so the candidate cannot advance to safety screening." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-idebenone-1 -->

**To proceed, the following is needed:**
- Obtain the EMA product information (warnings and contraindications) to complete safety screening
- Obtain mechanism of action data (e.g., from DrugBank)
- Run a systematic literature and trial search on idebenone in porphyria and other liver diseases
- Establish preclinical evidence of a mechanistic link to hepatic porphyria
- Clarify the reason for withdrawal of the Raxone authorization and its implications for availability
- Assess route and formulation compatibility for the proposed indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization (Raxone) is cancelled, and safety data could not be retrieved, so the candidate cannot advance to safety screening" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Raxone added as a quotation | Added a sourced section | [Raxone — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/raxone-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

