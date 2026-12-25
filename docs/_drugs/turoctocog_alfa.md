---
layout: default
title: Turoctocog Alfa
parent: AI Predictions (L5)
nav_order: 645
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Turoctocog Alfa: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Treatment and prophylaxis of bleeding in patients with haemophilia A…"
monitor_inn: "Turoctocog alfa"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency", "thrombotic thrombocytopenic purpura", "hereditary thrombocytosis with transverse limb defect"]
---

# Turoctocog Alfa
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

## Turoctocog alfa: From Haemophilia A to Primary Release Disorder of Platelets
{: .text-alpha }

## One-Sentence Summary

Turoctocog alfa is a recombinant B-domain-truncated factor VIII product, originally used to treat and prevent bleeding in patients with haemophilia A.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency). Can be used for all age groups. |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of turoctocog alfa as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, turoctocog alfa is a recombinant factor VIII (FVIII) replacement. Its efficacy in haemophilia A comes from supplying the missing clotting factor.

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Primary release disorders of platelets arise from intrinsic defects in platelet secretion, not from FVIII deficiency. Replacing FVIII is therefore not expected to correct the problem, and **no mechanistic rationale is supported**.

The other top predictions show the same pattern. Most are platelet disorders (pseudo-von Willebrand disease, Glanzmann thrombasthenia, Scott syndrome, collagen receptor defects, constitutional thrombocytopenia) whose primary defect FVIII does not address. The most biologically plausible is **acquired coagulation factor deficiency** (rank 5), for example acquired haemophilia A. However, these conditions are heterogeneous and often involve inhibitors that neutralize FVIII, so this remains a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002719 | NovoEight | turoctocog alfa | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-turoctocog_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for NovoEight (EMA product number EMEA/H/C/002719), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency).
> NovoEight can be used for all age groups.

Source: [NovoEight — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/novoeight-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002719; product information updated 19/05/2021; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-turoctocog_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

Safety-relevant points from the prediction review:
- **Thrombotic concern**: For thrombotic thrombocytopenic purpura (rank 9), giving a procoagulant FVIII product is mechanistically counterproductive and could carry thrombotic risk. For hereditary thrombocytosis with transverse limb defect (rank 10), a procoagulant raises similar thrombotic concerns.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is based only on a network score. There are no clinical trials or publications, and the proposed mechanism does not hold, because platelet release defects are not caused by FVIII deficiency.

<!-- review:begin eu-lic-20261106-turoctocog_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications, and the proposed mechanism does not hold, because platelet release defects are not caused by FVIII deficiency. The product's EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-turoctocog_alfa-1 -->

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank
- Warnings and contraindications from the EMA product information
- Disease-level review of acquired coagulation factor deficiency (rank 5) as a possible research question, particularly acquired haemophilia A with inhibitors
- Clarification of the non-standard disease name "flood factor deficiency" (rank 8) before any assessment
- Any preclinical or clinical evidence supporting FVIII use in the predicted conditions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for NovoEight added as a quotation | Added a sourced section | [NovoEight — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/novoeight-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

