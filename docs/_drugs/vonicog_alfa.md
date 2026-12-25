---
layout: default
title: Vonicog Alfa
parent: AI Predictions (L5)
nav_order: 675
evidence_level: L5
indication_count: 8
monitor_inn: "Vonicog Alfa"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "hemophilia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
last_modified_at: 2026-12-25
description: "Vonicog Alfa: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Prevention and treatment of haemorrhage or surgical bleeding in adult…"
---

# Vonicog Alfa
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

## Vonicog Alfa: From von Willebrand Disease to Primary Release Disorder of Platelets
{: .text-alpha }

## One-Sentence Summary

Vonicog alfa is a recombinant von Willebrand factor (VWF) originally used to prevent and treat bleeding in adults with von Willebrand disease (VWD).
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials or publications** currently support this specific prediction.
The model's top-ranked predictions are network-based only and are not backed by direct studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention and treatment of haemorrhage or surgical bleeding in adults (18 years and older) with von Willebrand disease, when desmopressin alone is ineffective or contraindicated |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of vonicog alfa as: von Willebrand factor exogenous protein ([ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873), CC BY-SA 3.0; accessed 2026-11-19.) Vonicog alfa is recombinant VWF, which mediates platelet adhesion and aggregation at sites of vascular injury and carries Factor VIII. Its efficacy in von Willebrand disease is the basis of its authorization.

For primary release disorder of platelets, the defect lies in the platelet's own granule content or signaling. Exogenous VWF is therefore not expected to correct it. The high TxGNN score reflects a network-based association only, and the mechanistic link is weak.

Other predictions follow the same pattern. Glanzmann thrombasthenia (a defective platelet GPIIb/IIIa receptor), Scott syndrome (a platelet phosphatidylserine exposure defect), collagen receptor defects and constitutional thrombocytopenias all involve abnormalities in platelets themselves, not a VWF shortage. The predicted "flood factor deficiency" cannot be confidently mapped to a defined clinical entity. "Acquired coagulation factor deficiency" is too broad to be testable; a narrower question such as acquired von Willebrand syndrome would be more meaningful.

Hemophilia is the only prediction with indirect literature, with a plausible link through VWF stabilizing Factor VIII. However, the EU label explicitly states vonicog alfa should not be used to treat Haemophilia A.

## Clinical Trial Evidence

Currently no related clinical trials registered for the predicted indication.

## Literature Evidence

No publications were found for the top-ranked prediction (primary release disorder of platelets). The only literature retrieved relates to the third-ranked prediction, hemophilia, and none of it studies hemophilia directly:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35439298](https://pubmed.ncbi.nlm.nih.gov/35439298/) | 2022 | Phase 3 trial | Blood | Recombinant VWF prophylaxis in adults with severe VWD (not hemophilia) |
| [37332615](https://pubmed.ncbi.nlm.nih.gov/37332615/) | 2023 | PK/PD comparison | J Blood Med | Recombinant vs plasma-derived VWF in type 3 VWD |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Review | Curr Pharm Des | Narrative review of new hemostatic agents and perioperative anesthetic considerations |
| [37926687](https://pubmed.ncbi.nlm.nih.gov/37926687/) | 2024 | In vitro / survey | Haemophilia | Laboratory methods for measuring recombinant and plasma-derived VWF |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004454 | Veyvondi | vonicog alfa | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-vonicog_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Veyvondi (EMA product number EMEA/H/C/004454), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Prevention and treatment of haemorrhage or surgical bleeding in adults (aged 18 years and older) with von Willebrand disease (VWD), when desmopressin (DDAVP) treatment alone is ineffective or contraindicated.

Source: [Veyvondi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/veyvondi-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004454; product information updated 15/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-vonicog_alfa-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies vonicog alfa in primary release disorder of platelets, so the evidence level is L5 (model prediction only). The platelet-intrinsic nature of the defect makes a VWF replacement benefit mechanistically unlikely.

**To proceed, the following is needed:**
- Mechanism of action data and SmPC warnings and contraindications
- Mechanistic and preclinical studies testing whether VWF replacement affects platelet function in release disorders
- Clarification of ambiguous predicted terms (e.g., "flood factor deficiency") and consideration of a narrower, more testable indication such as acquired von Willebrand syndrome

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Veyvondi added as a quotation | Added a sourced section | [Veyvondi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/veyvondi-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

