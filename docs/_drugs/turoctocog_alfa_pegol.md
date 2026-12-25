---
layout: default
title: Turoctocog Alfa Pegol
parent: AI Predictions (L5)
nav_order: 646
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Turoctocog Alfa Pegol: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Treatment and prophylaxis of bleeding in patients with haemophilia A…"
monitor_inn: "Turoctocog alfa pegol"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency", "hereditary thrombocytosis with transverse limb defect", "fetal and neonatal alloimmune thrombocytopenia"]
---

# Turoctocog Alfa Pegol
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

## Turoctocog alfa pegol: From Haemophilia A to Primary Release Disorder of Platelets
{: .text-alpha }

## One-Sentence Summary

Turoctocog alfa pegol (marketed as Esperoct) is a PEGylated recombinant factor VIII, originally used to treat and prevent bleeding in haemophilia A.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency). Can be used for all age groups. |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of turoctocog alfa pegol as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL5315071 (turoctocog alfa pegol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315071), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, turoctocog alfa pegol is a PEGylated recombinant factor VIII. It replaces the deficient coagulation factor in haemophilia A, and its efficacy in that condition is the basis of its authorisation.

Primary release disorder of platelets is caused by a functional defect in platelets, not by a lack of factor VIII. Replacing FVIII therefore does not address the underlying problem. The very high TxGNN score (1.0000) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions show the same pattern. Examples are pseudo-von Willebrand disease, Glanzmann thrombasthenia, Scott syndrome, and collagen receptor defects. These are all platelet or platelet-surface disorders in which FVIII replacement does not correct the defect.

Two candidates deserve separate comment:
- **Acquired coagulation factor deficiency** (score 0.9997) is the most biologically plausible, because FVIII replacement makes sense when the deficiency is specifically of FVIII, as in acquired haemophilia A. However, that condition is usually driven by inhibitory autoantibodies that neutralise human-sequence FVIII, so bypassing agents or porcine FVIII are standard. The term is also broad and covers many other factors.
- **Flood factor deficiency** is an unclear term and may be an ontology artefact. The disease identity should be clarified before any evaluation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004883 | Esperoct | turoctocog alfa pegol | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-turoctocog_alfa_pegol-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Esperoct (EMA product number EMEA/H/C/004883), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency).
> Esperoct can be used for all age groups.

Source: [Esperoct — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/esperoct-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004883; product information updated 05/12/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-turoctocog_alfa_pegol-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

No drug-drug interaction records were found, and no contraindication edges were found in the knowledge graph.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials or literature. All ten predicted indications are rated L5 and Hold.

<!-- review:begin eu-lic-20261031-turoctocog_alfa_pegol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by the model score, with no clinical trials or literature. The mechanism does not fit a platelet disorder, and the only EU authorisation is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-turoctocog_alfa_pegol-1 -->

**To proceed, the following is needed:**
- Clarify the market status of Esperoct
- Obtain the product information (warnings and contraindications) from the EMA website, which is a blocking gap for safety screening
- Obtain mechanism of action data from DrugBank
- Systematic literature and trial searches for FVIII use in the predicted conditions
- If any candidate is pursued, start with acquired coagulation factor deficiency restricted to FVIII-specific deficiency, and clarify the identity of "flood factor deficiency"

<!-- review:begin eu-lic-20261106-turoctocog_alfa_pegol-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarify the market status of Esperoct and confirm the reason the EU authorisation was cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-turoctocog_alfa_pegol-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The mechanism does not fit a platelet disorder, and the only EU authorisation is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and confirm the reason the EU authorisation was cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL5315071 (turoctocog alfa pegol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315071) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Esperoct added as a quotation | Added a sourced section | [Esperoct — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/esperoct-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

