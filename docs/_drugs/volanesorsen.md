---
layout: default
title: Volanesorsen
parent: AI Predictions (L5)
nav_order: 674
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Volanesorsen: predicted new indication megaloblastic anemia (disease) (evidence level L5). Approved use: Adjunct to diet in adult patients with genetically confirmed familial…"
monitor_inn: "Volanesorsen"
predicted_indications: ["megaloblastic anemia (disease)", "sclerosing cholangitis", "sickle cell disease and related diseases", "sickle cell-hemoglobin c disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "meningococcal infection", "paroxysmal nocturnal hemoglobinuria"]
---

# Volanesorsen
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

## Volanesorsen: From Familial Chylomicronemia Syndrome to megaloblastic anemia (disease)
{: .text-alpha }

## One-Sentence Summary

Volanesorsen is an antisense oligonucleotide originally used as an add-on to diet in adults with genetically confirmed familial chylomicronemia syndrome (FCS) who are at high risk of pancreatitis.
The TxGNN model predicts it may be effective for **megaloblastic anemia**, but **no clinical trials and no publications** currently support this prediction.

<!-- review:begin eu-lic-20261106-volanesorsen-3 -->

> **Review correction (2026-11-24)**: Originally stated: "The TxGNN model predicts it may be effective for **megaloblastic anemia**, but **no clinical trials and no publications** currently support this prediction, and the EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-volanesorsen-3 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Adjunct to diet in adult patients with genetically confirmed familial chylomicronemia syndrome (FCS) and at high risk for pancreatitis, in whom response to diet and triglyceride-lowering therapy has been inadequate |
| Predicted New Indication | Megaloblastic anemia |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of volanesorsen as: Apolipoprotein C-III mRNA 3'UTR antisense inhibitor ([ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989), CC BY-SA 3.0; accessed 2026-12-01.) Volanesorsen is known to be an antisense oligonucleotide that targets APOC3 mRNA to lower triglycerides. Its efficacy in FCS relates to lipid metabolism.

Megaloblastic anemia results from vitamin B12 or folate deficiency, which impairs DNA synthesis in blood-cell precursors. There is no known link between this process and APOC3 inhibition, and the data compiled for this report supports no mechanistic connection.

The very high TxGNN score (1.0000) is a model output only. It comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as evidence of efficacy. Other top-ranked predictions, such as the sickle cell disease variants, show nearly identical scores and also have no supporting evidence. This suggests the scores are correlated, ontology-driven outputs rather than independent signals.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004538 | Waylivra | volanesorsen sodium | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-volanesorsen-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Waylivra (EMA product number EMEA/H/C/004538), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Waylivra is indicated as an adjunct to diet in adult patients with genetically confirmed familial chylomicronemia syndrome (FCS) and at high risk for pancreatitis, in whom response to diet and triglyceride lowering therapy has been inadequate.

Source: [Waylivra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/waylivra-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004538; product information updated 23/03/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-volanesorsen-1 -->

## Cytotoxicity

Not applicable. Volanesorsen is not an antineoplastic drug, so this section is omitted.

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph lists **thrombocytopenia** as a contraindication-related disease for this drug. This comes from graph data, not from label text. It is particularly relevant if the drug were considered for hematologic conditions.

Please refer to the SmPC for full safety information, including warnings, contraindications and drug interactions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests solely on a model score, with no clinical trials, no literature and no plausible mechanistic link between APOC3 knockdown and megaloblastic anemia. In addition, the thrombocytopenia signal is a concern in hematologic patients.

<!-- review:begin eu-lic-20261106-volanesorsen-1 -->

> **Review correction (2026-11-24)**: Originally stated: "In addition, the EU authorization is cancelled and the thrombocytopenia signal is a concern in hematologic patients." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-volanesorsen-1 -->

**To proceed, the following is needed:**
- Mechanism-of-action data from DrugBank, to assess any biological connection
- Warnings and contraindications from the EMA product information (SmPC), to enable safety screening
- Any preclinical or clinical evidence linking APOC3 inhibition to megaloblastic anemia
- A review of the thrombocytopenia risk in the target population
- Clarification of the regulatory and supply status

<!-- review:begin eu-lic-20261106-volanesorsen-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the regulatory and supply status, given that the EU authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-volanesorsen-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "the EU authorization is cancelled and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given that the EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and the EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Waylivra added as a quotation | Added a sourced section | [Waylivra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/waylivra-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

