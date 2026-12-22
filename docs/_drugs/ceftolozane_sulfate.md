---
layout: default
title: Ceftolozane Sulfate
parent: AI Predictions (L5)
nav_order: 141
evidence_level: L5
indication_count: 10
drugbank_id: DB09050
monitor_inn: "Ceftolozane"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
last_modified_at: 2026-12-22
description: "Ceftolozane Sulfate: predicted new indication Ureaplasma urethritis (evidence level L5). In the EU: 1 EMA central authorisation (1 valid)"
---

# Ceftolozane Sulfate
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

## Ceftolozane Sulfate: Ureaplasma urethritis
{: .text-alpha }

## One-Sentence Summary

Ceftolozane sulfate is a cephalosporin-class antibacterial that blocks bacterial cell-wall synthesis.
The TxGNN model predicts it may be useful for **Ureaplasma urethritis**, but the data compiled for this report contain **0 clinical trials** and **0 publications** on this disease.
The prediction rests on the model alone, and its biological plausibility is doubtful.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ureaplasma urethritis |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ceftolozane sulfate as: Bacterial penicillin-binding protein inhibitor ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0; accessed 2026-12-22.) Ceftolozane belongs to the beta-lactam cephalosporin class. These drugs inhibit bacterial penicillin-binding proteins and so block peptidoglycan cell-wall synthesis. Ceftolozane is optimised for *Pseudomonas aeruginosa* and other resistant Gram-negative bacilli.

The mechanism argues against this prediction. *Ureaplasma* species have no cell wall, so beta-lactam antibiotics are expected to be intrinsically inactive against them. The high score most likely reflects a generic "antibacterial for genitourinary infection" association rather than a true pharmacological link. The model score alone is not a reason to expect efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003772 | Zerbaxa | ceftolozane sulfate; tazobactam sodium | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications (evidence level L5). It also conflicts with the known biology: *Ureaplasma* has no cell wall, so a beta-lactam is not expected to work.

**To proceed, the following is needed:**
- In vitro susceptibility data for ceftolozane against *Ureaplasma* species, to test the basic plausibility of the prediction
- Detailed mechanism-of-action data (MOA)
- Safety information from the SmPC (warnings and contraindications), which could not be compiled for this report
- Any clinical or preclinical study that directly addresses *Ureaplasma* urethritis; without one, the evidence level stays at L5

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data for ceftolozane are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

