---
layout: default
title: Indacaterol Acetate
parent: AI Predictions (L5)
nav_order: 336
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-12-22
description: "Indacaterol Acetate: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5)."
---

# Indacaterol Acetate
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

## Indacaterol Acetate: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Indacaterol acetate is an ultra-long-acting beta-2 adrenergic agonist that is currently marketed in the European Union.
The TxGNN model predicts it may be useful for **nephrogenic syndrome of inappropriate antidiuresis** (score 0.9954).
However, the data compiled for this report contain **no clinical trials and no publications** on this disease, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Onbrez Breezhaler is indicated for maintenance bronchodilator treatment of airflow obstruction in adult patients with chronic obstructive pulmonary disease. |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 8 of 10) |
| Number of Authorizations | 10 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of indacaterol acetate as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; accessed 2026-12-22.) Indacaterol is known to be a beta-2 adrenergic receptor agonist. It acts through Gs-coupled signalling that raises intracellular cAMP.

Nephrogenic syndrome of inappropriate antidiuresis (NSIAD) is caused by gain-of-function variants in the vasopressin V2 receptor gene (*AVPR2*). The V2 receptor is also Gs-coupled and raises cAMP. This shared signalling feature is the only link visible between the drug and the disease, and it is superficial.

A direct mechanistic connection between beta-2 agonism and V2 receptor signalling has not been established. In NSIAD the receptor is already over-active, so a drug that raises cAMP would not be expected to help. This is a computational prediction without pharmacological support in the available data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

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

## Safety Considerations

Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for this prediction is the model score of 0.9954. There are no trials or publications on this disease, and no established mechanism links beta-2 agonism to NSIAD. Under the evidence rules this places the prediction at level L5.

**To proceed, the following is needed:**
- Mechanism-of-action data (for example from DrugBank) and a mechanistic analysis of any plausible effect on V2 receptor or renal water-handling pathways
- Preclinical evidence, such as cell-based or animal-model data, showing an effect relevant to NSIAD
- Any case reports or clinical observations in patients with NSIAD
- Safety information from the SmPC, reviewed for suitability in this patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data for this drug are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

