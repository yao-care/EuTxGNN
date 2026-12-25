---
layout: default
title: Mannitol
parent: AI Predictions (L5)
nav_order: 386
evidence_level: L5
indication_count: 9
monitor_inn: "Mannitol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
last_modified_at: 2026-12-25
description: "Mannitol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Cystic fibrosis (CF) in adults aged 18 years and above…"
---

# Mannitol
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

## Mannitol: From Cystic Fibrosis to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Mannitol (EU brand name of the inhaled product: Bronchitol) is originally used as add-on therapy for cystic fibrosis in adults.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**, but there are **0 clinical trials** and only **1 general review** in the data compiled for this report, and that review does not study this disease directly. This is a computational prediction only.

<!-- review:begin eu-lic-20261201s-mannitol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Mannitol (marketed in the EU as the inhaled product Bronchitol) is originally used as add-on therapy for cystic fibrosis in adults." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-mannitol-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Cystic fibrosis (CF) in adults aged 18 years and above, as add-on therapy to best standard of care |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mannitol: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), label version 2025-08-26; accessed 2026-11-19.) Mannitol is an osmotic agent. In theory, an osmotic agent could promote water excretion through osmotic diuresis, which is the only mechanistic link to this condition.

Nephrogenic syndrome of inappropriate antidiuresis is a gain-of-function disorder of the vasopressin V2 receptor that causes hyponatremia. The only retrieved paper is a general review of pitfalls in evaluating hyponatremia. It does not support the use of mannitol in this disorder. Osmotic diuresis could also worsen sodium balance. The original indication (inhaled mannitol for cystic fibrosis) has a different mechanism and route from this prediction, so the high score should be treated as a model output rather than supporting evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Review | European Journal of Internal Medicine | General review of common pitfalls in evaluating hyponatremia; does not address mannitol use in this disorder |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001252 | Bronchitol | mannitol | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-mannitol-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Bronchitol (EMA product number EMEA/H/C/001252), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Bronchitol is indicated for the treatment of cystic fibrosis (CF) in adults aged 18 years and above as an add-on therapy to best standard of care.

Source: [Bronchitol — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bronchitol-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001252; product information updated 17/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-mannitol-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** The TxGNN knowledge graph records contraindication relations between mannitol and conditions including liver failure, hepatic encephalopathy, anuria, impaired renal function, pulmonary edema, intracranial hemorrhage, thrombocytopenia, neutropenia, anemia, porphyria and sleep apnea syndromes. These come from the graph and have not been checked against the product label.
- **Drug Interactions:** 100 interactions were found in total. Examples include a Major interaction with amikacin, and Moderate interactions with formoterol, salbutamol, arformoterol, carbamazepine, citalopram, captopril, benazepril, dapagliflozin, canagliflozin and bisacodyl.
- **Prediction-specific concern:** Osmotic diuresis may worsen sodium balance in a patient with hyponatremia.

Please refer to the SmPC for the full label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials and no study that directly addresses nephrogenic syndrome of inappropriate antidiuresis. The only literature is a general hyponatremia review, so the evidence level is L5. The proposed mechanism is also questionable, since osmotic diuresis could worsen sodium balance.

**To proceed, the following is needed:**
- Mechanism of action data for mannitol
- Label warnings and contraindications from the EMA product information (SmPC)
- Preclinical or case-level evidence that mannitol has a benefit in this V2 receptor gain-of-function disorder
- A safety assessment of osmotic diuresis and sodium balance in hyponatremic patients
- Assessment of route compatibility, since the licensed product is an inhaled formulation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-01 | “marketed in the EU as Bronchitol” → EU brand name Bronchitol | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Bronchitol added as a quotation | Added a sourced section | [Bronchitol — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bronchitol-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

