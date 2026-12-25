---
layout: default
title: Moroctocog Alfa
parent: AI Predictions (L5)
nav_order: 417
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "Moroctocog alfa"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
description: "Moroctocog Alfa: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Treatment and prophylaxis of bleeding in patients with haemophilia A…"
---

# Moroctocog Alfa
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Moroctocog Alfa: Primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Moroctocog alfa is a recombinant B-domain-deleted factor VIII, originally used to treat and prevent bleeding in patients with haemophilia A.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**,
but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor-VIII deficiency). ReFacto AF is appropriate for use in adults and children of all ages, including newborns. ReFacto AF does not contain von-Willebrand factor, and hence is not indicated in von-Willebrand's diseas |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of moroctocog alfa as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, moroctocog alfa is a recombinant B-domain-deleted factor VIII. It replaces the missing FVIII activity in the intrinsic coagulation pathway, which is why it works in haemophilia A.

The predicted disease is a different kind of problem. Primary release disorder of platelets is a defect in platelet granule content or secretion, not a lack of FVIII. Replacing FVIII would not be expected to correct that defect. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases (all are bleeding disorders), not biological evidence.

The other nine predictions show the same pattern. Most involve platelet or vascular defects with normal FVIII levels:

- **Pseudo-von Willebrand disease (0.9997)**: The primary defect lies in the platelets (GP1BA gain-of-function). The product label states that moroctocog alfa contains no von Willebrand factor and is not indicated in von Willebrand disease.
- **Glanzmann thrombasthenia (0.9997)**: This is an integrin αIIbβ3 defect with normal coagulation factors. Established management uses platelet transfusion and recombinant factor VIIa.
- **Acquired coagulation factor deficiency (0.9988)**: This is the most plausible of the predictions, since acquired FVIII deficiency could in principle be treated with FVIII replacement. However, the category is heterogeneous. Acquired haemophilia A is autoantibody-mediated and usually needs bypassing agents and immunosuppression. This is classed as a research question, not a treatment candidate.
- **Scott syndrome, collagen receptor defect bleeding diathesis, constitutional thrombocytopenia**: These are platelet-intrinsic defects with no direct link to FVIII.
- **"Flood factor deficiency"**: The term is ambiguous and may be a nomenclature artifact. It needs to be checked against a standard ontology.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000232 | ReFacto AF | moroctocog alfa | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-moroctocog_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for ReFacto AF (EMA product number EMEA/H/C/000232), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment and prophylaxis of bleeding in patients with haemophilia A (congenital factor VIII deficiency).
> ReFacto AF is appropriate for use in adults and children of all ages, including newborns.

Source: [ReFacto AF — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/refacto-af-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000232; product information updated 01/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-moroctocog_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

Note from the label: moroctocog alfa contains no von Willebrand factor and is not indicated in von Willebrand's disease.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication has no clinical or published support (evidence level L5), and the mechanism does not fit. The disease is a platelet secretion defect, whereas the drug replaces FVIII.

<!-- review:begin eu-lic-20261031-moroctocog_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The disease is a platelet secretion defect, whereas the drug replaces FVIII. The only EU authorization is cancelled, and the safety data needed for screening are missing." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-moroctocog_alfa-1 -->

**To proceed, the following is needed:**
- Safety information (warnings and contraindications) from the EMA product information, which is currently a blocking gap
- Mechanism of action data from DrugBank
- Evidence that FVIII replacement can correct the platelet secretion defect, such as preclinical or mechanistic studies
- Disambiguation of "flood factor deficiency" against a standard disease ontology
- If any prediction is pursued further, "acquired coagulation factor deficiency" is the most reasonable candidate for a focused research question. It would need a defined patient subgroup, such as acquired FVIII deficiency without inhibitors.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled, and the safety data needed for screening are missing" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for ReFacto AF added as a quotation | Added a sourced section | [ReFacto AF — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/refacto-af-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

