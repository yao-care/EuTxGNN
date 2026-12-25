---
layout: default
title: Efmoroctocog Alfa
parent: AI Predictions (L5)
nav_order: 210
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Efmoroctocog Alfa: predicted new indication Pseudo-von Willebrand disease (evidence level L5). Approved use: Treatment and prophylaxis of bleeding in patients with haemophilia A…"
monitor_inn: "Efmoroctocog alfa"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Efmoroctocog Alfa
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

## Efmoroctocog alfa: From Haemophilia A to Pseudo-von Willebrand Disease
{: .text-alpha }

## One-Sentence Summary

Efmoroctocog alfa is a recombinant Fc-fused factor VIII product, originally used to treat and prevent bleeding in patients with haemophilia A.
The TxGNN model predicts it may be effective for **pseudo-von Willebrand disease**, but **no clinical trials and no publications** currently support this direction.
The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency); can be used for all age groups |
| Predicted New Indication | Pseudo-von Willebrand disease |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of efmoroctocog alfa as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, efmoroctocog alfa is a recombinant factor VIII linked to an Fc fragment. Its efficacy in haemophilia A comes from replacing the missing factor VIII.

Pseudo-von Willebrand disease (platelet-type VWD) is caused by a gain-of-function defect in platelet GPIbα. This increases binding to von Willebrand factor (VWF), leading to loss of high-molecular-weight VWF multimers and thrombocytopenia. Supplying factor VIII does not correct this primary platelet/VWF defect. A secondary reduction in FVIII might occur in severe cases, but that link is speculative.

The high TxGNN score therefore comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related bleeding disorders, not biological evidence of a real mechanistic fit.

The other top-ranked predictions are also weak:
- **Platelet function disorders** (primary release disorder, Glanzmann thrombasthenia, Scott syndrome, collagen receptor defect, constitutional thrombocytopenia): the defect is in platelets, not in factor VIII.
- **Fetal and neonatal alloimmune thrombocytopenia**: this is immune-mediated platelet destruction, and FVIII has no role.
- **Acquired coagulation factor deficiency**: this is the most conceptually plausible, but the category is broad. In acquired haemophilia A, inhibitory autoantibodies make FVIII replacement generally ineffective.
- **Haemophilia A with vascular abnormality**: this is essentially a subset of the approved indication rather than true repurposing.
- **Thrombotic thrombocytopenic purpura**: FVIII could theoretically raise thrombotic risk, so this prediction should not be acted upon.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003964 | Elocta | efmoroctocog alfa | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Elocta (EMA product number EMEA/H/C/003964), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency).
> ELOCTA can be used for all age groups.

Source: [Elocta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/elocta-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003964; product information updated 16/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

No drug-drug interaction records were found in the data compiled for this report. In addition, the theoretical risk of thrombosis in thrombotic thrombocytopenic purpura (a separate lower-ranked prediction) argues against extending use to that condition.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score, but there are no clinical trials or publications, so evidence is at the lowest level (L5). The disease's mechanism (a platelet GPIbα/VWF defect) is not one that FVIII replacement would be expected to correct.

<!-- review:begin eu-lic-20261031-efmoroctocog_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The disease's mechanism (a platelet GPIbα/VWF defect) is not one that FVIII replacement would be expected to correct. The product's only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-efmoroctocog_alfa-1 -->

**To proceed, the following is needed:**
- Mechanism of action data for efmoroctocog alfa
- Safety information (warnings and contraindications) from the SmPC, which was not available for this report
- Preclinical or mechanistic studies showing a rationale for FVIII in platelet-type VWD
- Any case reports or clinical literature in pseudo-von Willebrand disease
- Confirmation of current marketing and supply status in the EU
- If any alternative is pursued, review of **acquired coagulation factor deficiency**, restricted to specific subtypes and with attention to inhibitor status, as the most plausible of the ten predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Elocta added as a quotation | Added a sourced section | [Elocta — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/elocta-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

