---
layout: default
title: Indacaterol
parent: AI Predictions (L5)
nav_order: 319
drugbank_id: DB05039
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Indacaterol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Maintenance bronchodilator treatment of airflow obstruction in adults…"
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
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

## Indacaterol: From Chronic Obstructive Pulmonary Disease to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Indacaterol is an ultra-long-acting inhaled beta2-agonist, originally authorized in the EU as a maintenance bronchodilator for adults with chronic obstructive pulmonary disease (COPD).
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**, but **no clinical trials and no publications** currently support this prediction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Maintenance bronchodilator treatment of airflow obstruction in adults with COPD |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 (model prediction only) |
| EU Market Status | Marketed (valid licences: 8 of 10) |
| Number of Authorizations | 10 (valid: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of indacaterol as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; accessed 2026-12-01.) Indacaterol is a long-acting beta2-adrenergic agonist. Its efficacy in COPD comes from relaxing airway smooth muscle through cAMP signalling.

The link to NSIAD is weak. A beta2-agonist could theoretically modulate renal water handling through cAMP and vasopressin V2 receptor signalling. However, NSIAD is caused by activating mutations of the V2 receptor (AVPR2), the primary defect. A beta2-agonist is therefore unlikely to correct it. The high score (0.9954) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so the prediction should be treated as a hypothesis only.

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
| EMEA/H/C/001114 | Onbrez Breezhaler | indacaterol maleate | Valid |
| EMEA/H/C/002679 | Ultibro Breezhaler | indacaterol; glycopyrronium bromide | Valid |
| EMEA/H/C/003755 | Xoterna Breezhaler | indacaterol; glycopyrronium bromide | Valid |
| EMEA/H/C/003875 | Ulunar Breezhaler | glycopyrronium bromide; indacaterol maleate | Valid |
| EMEA/H/C/005061 | Enerzair Breezhaler | indacaterol; glycopyrronium bromide; mometasone | Valid |
| EMEA/H/C/005067 | Atectura Breezhaler | indacaterol acetate; mometasone furoate | Valid |
| EMEA/H/C/005516 | Bemrist Breezhaler | indacaterol; mometasone furoate | Valid |
| EMEA/H/C/005518 | Zimbus Breezhaler | glycopyrronium bromide; Indacaterol (acetate); mometasone furoate | Valid |
| EMEA/H/C/001210 | Oslif Breezhaler | indacaterol maleate | Withdrawn |
| EMEA/H/C/001211 | Hirobriz Breezhaler | indacaterol maleate | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-indacaterol-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Onbrez Breezhaler (EMA product number EMEA/H/C/001114), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Onbrez Breezhaler is indicated for maintenance bronchodilator treatment of airflow obstruction in adult patients with chronic obstructive pulmonary disease (COPD).

Source: [Onbrez Breezhaler — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/onbrez-breezhaler-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001114; product information updated 18/11/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-indacaterol-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (drug-disease contraindication links from the TxGNN knowledge graph, not label text): hypertension, long QT syndrome (including familial), sudden cardiac arrest, heart conduction disease, coronary artery disease, epilepsy, diabetes mellitus, hyperglycemia, diabetic ketoacidosis, potassium deficiency, and thyrotoxicosis/hyperthyroidism/Graves disease.
- **Drug Interactions**: 100 interactions were identified. Those shown below are examples.
  - **Moderate:**
    - Antidiabetic agents (acarbose, metformin, pioglitazone, alogliptin, saxagliptin, albiglutide, canagliflozin, dapagliflozin, chlorpropamide)
    - Epinephrine
    - Isometheptene
    - Famotidine
    - Clarithromycin
  - **Minor:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, beclomethasone, triamcinolone) and aprepitant.

For warnings and contraindications from the product label, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone. There are no trials or publications, and the proposed mechanism is implausible given that NSIAD is driven by a V2 receptor defect. 

<!-- review:begin eu-lic-20261106-indacaterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed in this country, with 3 valid licences of 3." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-indacaterol-1 -->

Among the other top-10 predictions, only **bronchial disease** (rank 7) has substantive supporting evidence, mainly published asthma Phase 3 data on indacaterol-containing combinations. That is largely an extension of the approved COPD use rather than a novel repurposing. If pursued, it would need to be as a fixed-dose combination with an inhaled corticosteroid, because LABA monotherapy is contraindicated in asthma.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking beta2-agonism to NSIAD pathophysiology
- Mechanism of action data and warnings/contraindications from the SmPC
- Verification of current regulatory and availability status
- A cardiovascular, metabolic and electrolyte (potassium) safety assessment for the target population

<!-- review:begin eu-lic-20261106-indacaterol-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Verification of current regulatory and availability status, given that the drug is marketed in this country with 3 valid licences of 3" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-indacaterol-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "with 3 valid licences of 3" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with 3 valid licences of 3" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Onbrez Breezhaler added as a quotation | Added a sourced section | [Onbrez Breezhaler — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/onbrez-breezhaler-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

