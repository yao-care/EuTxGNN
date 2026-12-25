---
layout: default
title: Simoctocog Alfa
parent: AI Predictions (L5)
nav_order: 563
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Simoctocog Alfa: predicted new indication Pseudo-von Willebrand disease (evidence level L5). Approved use: Treatment and prophylaxis of bleeding in patients with haemophilia A…"
monitor_inn: "Simoctocog alfa"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Simoctocog Alfa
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

## Simoctocog alfa: From Haemophilia A to Pseudo-von Willebrand Disease
{: .text-alpha }

## One-Sentence Summary

Simoctocog alfa is a recombinant human factor VIII (FVIII) produced in a human cell line, originally used to treat and prevent bleeding in patients with haemophilia A.
The TxGNN model predicts it may be effective for **pseudo-von Willebrand disease**, but **no clinical trials and no publications** were found to support this direction, so it rests on a model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency), for all age groups |
| Predicted New Indication | Pseudo-von Willebrand disease |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of simoctocog alfa as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, simoctocog alfa is a recombinant FVIII replacement product. Its efficacy in haemophilia A comes from supplying the missing FVIII cofactor in the coagulation cascade.

Pseudo-von Willebrand disease (platelet-type von Willebrand disease) is a different problem. A gain-of-function defect in the platelet GPIb-alpha receptor increases binding to von Willebrand factor (VWF) and causes loss of high-molecular-weight VWF multimers. FVIII replacement does not correct this platelet receptor defect. Any link is indirect, through the FVIII/VWF complex, and speculative. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predicted indications (all with no trials or literature):**

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Assessment |
|------|------|------|------|------|
| 2 | Primary release disorder of platelets | 1.0000 | L5 | Platelet function defect; no rationale for FVIII |
| 3 | Glanzmann thrombasthenia | 1.0000 | L5 | Integrin defect; FVIII does not address it |
| 4 | Scott syndrome | 0.9997 | L5 | Missing phospholipid surface; theoretical link only |
| 5 | Acquired coagulation factor deficiency | 0.9995 | L5 | Most plausible in principle (e.g. FVIII-specific deficiency without inhibitors); research question only |
| 6 | Bleeding diathesis due to a collagen receptor defect | 0.9992 | L5 | Primary platelet defect with normal FVIII |
| 7 | Hemorrhagic disorder due to constitutional thrombocytopenia | 0.9992 | L5 | Bleeding from platelet deficiency, not FVIII |
| 8 | Fetal and neonatal alloimmune thrombocytopenia | 0.9984 | L5 | Immune platelet destruction; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |
| 10 | Thrombotic thrombocytopenic purpura | 0.9972 | L5 | Prothrombotic condition; FVIII could pose a safety concern |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002813 | Nuwiq |  | Valid |
| EMEA/H/C/004459 | Vihuma | simoctocog alfa | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-simoctocog_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Vihuma (EMA product number EMEA/H/C/004459), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency).
> Vihuma can be used for all age groups.

Source: [Vihuma — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vihuma-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004459; product information updated 21/03/2023; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-simoctocog_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

For thrombotic thrombocytopenic purpura specifically, FVIII administration could theoretically worsen microvascular thrombosis, so this is a potential safety concern rather than a therapeutic opportunity.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, pseudo-von Willebrand disease, has a high model score but no clinical or literature support. Its mechanism (a platelet receptor defect) is not addressed by FVIII replacement.

<!-- review:begin eu-lic-20261106-simoctocog_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Its mechanism (a platelet receptor defect) is not addressed by FVIII replacement. Both EU authorizations are cancelled, which further limits practical availability." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-simoctocog_alfa-1 -->

**To proceed, the following is needed:**
- Safety information from the SmPC (warnings and contraindications), which is currently missing and blocks safety screening
- Mechanism of action data from DrugBank
- A systematic literature and trial search for the predicted indications
- If any direction is pursued, a narrowly defined research question, such as FVIII-specific acquired deficiency without inhibitors (rank 5) or the haemophilia A with vascular abnormality variant (rank 9), which are the most biologically plausible
- Confirmation of product availability

<!-- review:begin eu-lic-20261106-simoctocog_alfa-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Confirmation of product availability, given the cancelled authorizations" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-simoctocog_alfa-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Both EU authorizations are cancelled, which further limits practical availability" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled authorizations" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available from DrugBank for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Vihuma added as a quotation | Added a sourced section | [Vihuma — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vihuma-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

