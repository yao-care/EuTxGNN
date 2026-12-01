---
layout: default
title: Mometasone
parent: AI Predictions (L5)
nav_order: 415
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Mometasone: predicted new indication Primary cutaneous T-cell lymphoma (evidence level L5). Approved use: Maintenance treatment of asthma in adults and adolescents 12 years of…"
monitor_inn: "Mometasone"
predicted_indications: ["primary cutaneous T-cell lymphoma"]
---

# Mometasone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Mometasone: From Asthma to Primary Cutaneous T-Cell Lymphoma
{: .text-alpha }

## One-Sentence Summary

Mometasone is a corticosteroid, used in the EU as a component of inhaled combination products for the maintenance treatment of asthma.
The TxGNN model predicts it may be effective for **primary cutaneous T-cell lymphoma**,
but there are currently **no registered clinical trials** and only **2 case reports** in the literature, so the prediction rests largely on the model and general pharmacological reasoning.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Maintenance treatment of asthma in adults and adolescents 12 years of age and older not adequately controlled with inhaled corticosteroids and inhaled short-acting beta2-agonists |
| Predicted New Indication | Primary cutaneous T-cell lymphoma |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 4 of 4) |
| Number of Authorizations | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mometasone: "Mometasone furoate is a corticosteroid demonstrating potent anti-inflammatory activity. The precise mechanism of corticosteroid action on asthma is not known. Inflammation is an important component in the pathogenesis of asthma." ([DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac), label version 2026-07-07; accessed 2026-11-19.) Based on known pharmacology, mometasone acts on the glucocorticoid receptor (NR3C1). Activating this receptor produces anti-inflammatory and immunosuppressive effects, including reduced T-cell activation and cytokine production.

Primary cutaneous T-cell lymphomas, such as mycosis fungoides, are T-cell malignancies of the skin. Topical corticosteroids are an established skin-directed therapy for early-stage mycosis fungoides, so a biological link is plausible. Mometasone is also available as a topical product (for example, Elocon®), which fits skin-directed use.

There are important caveats. The data compiled for this report do not document mometasone use specifically in this condition. The two literature items are case reports: one describes a patient with pseudolymphoma (a benign mimic of lymphoma) in whom mometasone failed, and the other describes childhood mycosis fungoides. The EU authorizations are for inhaled asthma products, not topical ones.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40821495](https://pubmed.ncbi.nlm.nih.gov/40821495/) | 2025 | Case report | Proceedings (Baylor University. Medical Center) | Refractory cutaneous pseudolymphoma, a benign mimic of cutaneous lymphoma. Mometasone and tacrolimus were unsuccessful, and the patient was then treated with tapinarof. |
| [25442255](https://pubmed.ncbi.nlm.nih.gov/25442255/) | 2015 | Case report | Journal of Cutaneous Pathology | An 11-year-old boy with CD8+CD56+ cytotoxic-phenotype mycosis fungoides, with a 7-year history of slowly progressive disease. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005061 | Enerzair Breezhaler | indacaterol; glycopyrronium bromide; mometasone | Valid |
| EMEA/H/C/005067 | Atectura Breezhaler | indacaterol acetate; mometasone furoate | Valid |
| EMEA/H/C/005516 | Bemrist Breezhaler | indacaterol; mometasone furoate | Valid |
| EMEA/H/C/005518 | Zimbus Breezhaler | glycopyrronium bromide; Indacaterol (acetate); mometasone furoate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-mometasone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four authorizations below are valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-mometasone-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query completed and returned one pharmacological entry, the glucocorticoid receptor (NR3C1), which is mometasone's target rather than an interacting drug. No drug-drug interactions with a defined severity level were identified.

Please refer to the SmPC for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no registered clinical trials and the only literature is two case reports, neither showing a benefit of mometasone in cutaneous T-cell lymphoma. The EU authorisations in the table under EU Market Information (Enerzair, Atectura, Bemrist and Zimbus Breezhaler) are inhaled asthma combinations, not skin-directed formulations. The evidence is at the L4 level and supports further research rather than development.

<!-- review:begin eu-lic-20261201s-mometasone-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed in this country, with all 4 of 4 licences valid, and the approved products are inhaled asthma combinations, not skin-directed formulations." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-mometasone-2 -->

**To proceed, the following is needed:**
- Mechanism of action data to support the mechanistic-link analysis
- Warnings and contraindications from the SmPC, which are required for safety screening
- Literature or trial data on topical mometasone in early-stage mycosis fungoides or other cutaneous T-cell lymphomas, compared with other topical corticosteroids
- Assessment of route and formulation compatibility, since the authorized products are inhaled and a topical formulation would be needed
- Clarification of the regulatory status (see the Quick Overview and the table under EU Market Information)

<!-- review:begin eu-lic-20261201s-mometasone-3 -->

> **Review correction (2026-12-01)**: Originally stated: "Clarification of the regulatory status given that the drug is marketed with 4 of 4 licences valid" Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-mometasone-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac) |
| 2026-12-01 | “All four authorizations below are valid” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “all 4 of 4 licences valid; inhaled combinations” → the named Breezhaler products are inhaled combinations | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “marketed with 4 of 4 licences valid” → pointer | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

