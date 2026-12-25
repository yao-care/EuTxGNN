---
layout: default
title: Teriparatide
parent: AI Predictions (L5)
nav_order: 605
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Teriparatide: predicted new indication Duodenal ulcer (evidence level L5). Approved use: Treatment of osteoporosis in postmenopausal women and in men at incre…"
monitor_inn: "Teriparatide"
predicted_indications: ["duodenal ulcer (disease)", "non-syndromic esophageal malformation", "duodenal obstruction", "duodenogastric reflux", "esophageal disease", "Worth syndrome", "autosomal dominant neovascular inflammatory vitreoretinopathy", "succinyl-CoA:3-ketoacid CoA transferase deficiency", "amenorrhea (disease)"]
---

# Teriparatide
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

## Teriparatide: From Osteoporosis to Duodenal Ulcer
{: .text-alpha }

## One-Sentence Summary

Teriparatide is a parathyroid hormone fragment (PTH 1-34) originally used to treat osteoporosis in postmenopausal women, in men at increased fracture risk, and in glucocorticoid-associated osteoporosis.
The TxGNN model predicts it may be effective for **duodenal ulcer**, but **no clinical trials and no publications** currently support this prediction, so it is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of osteoporosis in postmenopausal women and in men at increased risk of fracture; osteoporosis associated with sustained systemic glucocorticoid therapy |
| Predicted New Indication | Duodenal ulcer |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 (model prediction only) |
| EU Market Status | Marketed (valid licences: 8 of 9) |
| Number of Authorizations | 9 (valid: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for teriparatide: "Endogenous 84-amino acid parathyroid hormone (PTH) is the primary regulator of calcium and phosphate metabolism in bone and kidney. Physiological actions of PTH include regulation of bone metabolism, renal tubular reabsorption of calcium and phosphate, and intestinal calcium absorption. […] The biological actions of PTH and teriparatide are mediated through binding to specific high-affinity cell-surface receptors." ([DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c), label version 2026-08-31; accessed 2026-11-19.) Pharmacology data show that teriparatide, the human PTH(1-34) peptide, acts on the PTH1 receptor (PTH1R) and also binds the PTH2 receptor. Its established clinical effect is bone-forming (anabolic) action in osteoporosis.

We could not identify a plausible link between this bone-remodeling mechanism and duodenal ulcer. Duodenal ulcer is a gastrointestinal mucosal disease, and nothing in the compiled data connects PTH1R signaling to gastric acid, mucosal defense or *H. pylori*-related disease. The very high score (0.9986, model rank 1979) is not backed by any trial or publication, so it should be treated as a hypothesis-generating output rather than a credible repurposing lead.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

The table lists five of them.

<!-- review:begin eu-lic-20261106-teriparatide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All seven EU centralized authorizations are valid. The table lists five of them." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-teriparatide-1 -->

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000425 | Forsteo | teriparatide | Valid |
| EMEA/H/C/003916 | Terrosa | teriparatide | Valid |
| EMEA/H/C/004368 | Movymia | teriparatide | Valid |
| EMEA/H/C/004932 | Kauliv | teriparatide | Valid |
| EMEA/H/C/005087 | Livogiva | teriparatide | Valid |
| EMEA/H/C/005793 | Teriparatide Sun | teriparatide | Valid |
| EMEA/H/C/005827 | Sondelbay | teriparatide | Valid |
| EMEA/H/C/006688 | Zandoriah | teriparatide | Valid |
| EMEA/H/C/005388 | Qutavina | teriparatide | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-teriparatide-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Forsteo (EMA product number EMEA/H/C/000425), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> FORSTEO is indicated in adults.
> Treatment of osteoporosis in postmenopausal women and in men at increased risk of fracture (see section 5.1). In postmenopausal women, a significant reduction in the incidence of vertebral and non- vertebral fractures but not hip fractures has been demonstrated.

Source: [Forsteo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/forsteo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000425; product information updated 28/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-teriparatide-1 -->

## Safety Considerations

- **Contraindication signals (from a drug-disease knowledge graph, not from label text):** hypotensive disorder, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, bone osteosarcoma, bone Paget disease, juvenile Paget disease, osteomalacia, rickets, urolithiasis, renal osteodystrophy, osteitis fibrosa, hyperparathyroidism. These should be verified against the SmPC.
- **Drug Interactions (8 records in total):**
  - Moderate: digoxin, digitoxin, topical calcitriol, topical calcipotriol
  - Minor: hydrochlorothiazide, furosemide

For label-based warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The duodenal ulcer prediction rests on a model score alone. There are no trials or publications, and no plausible mechanistic link to PTH1R-mediated bone biology. The evidence level is L5.

<!-- review:begin eu-lic-20261201s-teriparatide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are no trials or publications, no plausible mechanistic link to PTH1R-mediated bone biology, and all EU authorizations are currently valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-teriparatide-1 -->

**To proceed, the following is needed:**
- Detailed mechanism-of-action data and a credible biological hypothesis linking PTH1R signaling to duodenal ulcer
- Preclinical or retrospective evidence of any benefit in gastroduodenal disease
- Label-based safety data (SmPC warnings and contraindications) and confirmation of current EU market availability (e.g., biosimilar status)
- Consideration of better-supported lower-ranked predictions. In particular, pregnancy-associated osteoporosis (rank 8) has L3 evidence from observational cohorts, case series and systematic reviews with a strong mechanistic fit, and would be a more productive candidate to evaluate.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All seven EU centralized authorizations are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c) |
| 2026-12-01 | “…, and all EU authorizations are currently valid” → evidence points only | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Forsteo added as a quotation | Added a sourced section | [Forsteo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/forsteo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

