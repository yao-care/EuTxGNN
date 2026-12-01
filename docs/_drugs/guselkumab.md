---
layout: default
title: Guselkumab
parent: AI Predictions (L5)
nav_order: 298
evidence_level: L5
indication_count: 8
monitor_inn: "Guselkumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
last_modified_at: 2026-11-20
description: "Guselkumab: predicted new indication drug-induced osteoporosis (evidence level L5). Approved use: Adult plaque psoriasisTremfya is indicated for the treatment of moder…"
---

# Guselkumab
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

## Guselkumab: IL-23 p19 inhibitor (monoclonal antibody) → drug-induced osteoporosis
{: .text-alpha }

## One-Sentence Summary

Guselkumab is a monoclonal antibody that targets the IL-23 pathway (EU brand name Tremfya).
The TxGNN model predicts it may be relevant for **drug-induced osteoporosis**, but the data compiled for this report contain **no clinical trials and no publications** supporting this direction.
This is a model-only prediction and should be treated as a hypothesis.

<!-- review:begin eu-lic-20261201s-guselkumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Guselkumab is a monoclonal antibody that targets the IL-23 pathway and is marketed in the European Union as Tremfya." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-guselkumab-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Adult plaque psoriasisTremfya is indicated for the treatment of moderate to severe plaque psoriasis in adults who are candidates for systemic therapy.  Paediatric plaque psoriasisTremfya is indicated for the treatment of moderate to severe plaque psoriasis in children and adolescents from the age of |
| Predicted New Indication | drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for guselkumab: "Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses." ([DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56), label version 2026-10-20; accessed 2026-11-19.) Guselkumab is understood to be an antibody that blocks the IL-23 pathway, which sits upstream of IL-17 signalling in several immune-mediated inflammatory diseases.

IL-23/IL-17 signalling has been implicated in bone remodelling in inflammatory disease, which gives a loose biological reason why a model might connect this drug to a bone condition. However, a direct link to drug-induced osteoporosis is not supported by the supplied data. No trial or publication was found that studies guselkumab in this disease, so the prediction remains speculative.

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
| EMEA/H/C/004271 | Tremfya |  | Valid |

<!-- licenses:end -->

---

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 records in total. Items in the sample reviewed include:
- **Major**: adalimumab
- **Moderate**: warfarin, apixaban, rivaroxaban, dicoumarol, simvastatin, tacrolimus, theophylline, aminophylline, roflumilast, lidocaine, fentanyl, hydrocodone, nifedipine, and tetanus toxoid vaccine antigen
- **Minor**: zinc salts (sulfate, acetate, gluconate, chloride)

For warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9984), but no clinical trial or publication studies guselkumab in drug-induced osteoporosis, and no supported mechanism links IL-23 blockade to this condition. Evidence is at the model-prediction level only (L5).

**To proceed, the following is needed:**
- A literature and trial search specific to IL-23 blockade and bone loss, particularly glucocorticoid-induced osteoporosis
- Preclinical or mechanistic data showing a role for IL-23 in drug-induced bone loss
- Detailed mechanism-of-action data for guselkumab
- Warnings and contraindications from the SmPC for a safety review
- Clarification of the current status of the EU marketing authorization record

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |
| 2026-12-01 | “marketed in the EU” → EU brand name Tremfya | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

