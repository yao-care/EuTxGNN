---
layout: default
title: Fluticasone Furoate
parent: AI Predictions (L5)
nav_order: 268
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Fluticasone Furoate: predicted new indication Atopic eczema (evidence level L5). Approved use: Treatment of the symptoms of allergic rhinitis in adults…"
monitor_inn: "Fluticasone furoate"
predicted_indications: ["atopic eczema", "bronchitis", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "contact dermatitis", "occupational dermatitis", "phototoxic dermatitis"]
---

# Fluticasone Furoate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Fluticasone Furoate: From Allergic Rhinitis to Atopic Eczema
{: .text-alpha }

## One-Sentence Summary

Fluticasone furoate is a corticosteroid originally used to treat the symptoms of allergic rhinitis (as the EU product Avamys).
The TxGNN model predicts it may be effective for **atopic eczema**, but **no clinical trials** and only **2 low-tier publications** (a review and a case report, neither with efficacy data) are linked to this prediction, so the evidence is model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of the symptoms of allergic rhinitis in adults, adolescents (12 years and over) and children (6-11 years) |
| Predicted New Indication | Atopic eczema |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 5 of 7) |
| Number of Authorizations | 7 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluticasone furoate: "Fluticasone furoate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone furoate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is approximately 29.9 times that of dexamethasone and 1.7 times that of fluticasone propionate." ([DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440), label version 2025-03-06; accessed 2026-11-19.) Based on known information, fluticasone furoate is a potent glucocorticoid with anti-inflammatory and immunosuppressive effects. Its efficacy in allergic rhinitis, a Th2-driven allergic condition, is established, and mechanistically it may be applicable to other allergic inflammatory diseases such as atopic eczema.

Allergic rhinitis frequently coexists with atopic dermatitis, and the two share an allergic inflammatory background. This is the plausible basis for the model's prediction.

There are important limits. Fluticasone furoate is formulated for intranasal and inhaled delivery, and the data compiled for this report show no topical or dermatologic development. The high TxGNN score is a prediction only. The same applies to the other skin-related predictions (contact dermatitis, occupational dermatitis, phototoxic dermatitis, 2-hydroxyethyl methacrylate sensitization), which rest on class-level corticosteroid reasoning without drug-specific evidence.

**Other predicted indications.** The only prediction with substantial evidence is **obstructive lung disease** (L1, Proceed with Guardrails). It is largely an extension of the drug's existing respiratory use rather than a truly new indication, and the evidence comes from combination products (see the final section).

## Clinical Trial Evidence

Currently no related clinical trials registered for atopic eczema.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | Reviews adrenal suppression (HPA-axis effects) from intranasal corticosteroids in allergic rhinitis, which often coexists with asthma and atopic dermatitis. It does not assess efficacy in atopic eczema. |
| [40066386](https://pubmed.ncbi.nlm.nih.gov/40066386/) | 2025 | Case report | Indian J Otolaryngol Head Neck Surg | Allergen immunotherapy in a patient with autoimmune disease. Atopic dermatitis is mentioned only as one application of immunotherapy. No efficacy evidence for fluticasone furoate. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000770 | Avamys | fluticasone furoate | Valid |
| EMEA/H/C/002673 | Relvar Ellipta | fluticasone furoate; vilanterol | Valid |
| EMEA/H/C/002745 | Revinty Ellipta | fluticasone furoate; vilanterol trifenatate | Valid |
| EMEA/H/C/004363 | Trelegy Ellipta | fluticasone furoate; umeclidinium bromide; vilanterol trifenatate | Valid |
| EMEA/H/C/004781 | Elebrato Ellipta | fluticasone furoate; umeclidinium bromide; vilanterol trifenatate | Valid |
| EMEA/H/C/001019 | Alisade | fluticasone furoate | Lapsed |
| EMEA/H/C/005254 | Temybric Ellipta | fluticasone furoate; umeclidinium bromide; vilanterol trifenatate | Lapsed |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-fluticasone_furoate-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Avamys (EMA product number EMEA/H/C/000770), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Avamys is indicated in adults, adolescents and children (6 years and over)
> Avamys is indicated for the treatment of the symptoms of allergic rhinitis.

Source: [Avamys — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/avamys-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000770; product information updated 27/06/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-fluticasone_furoate-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease contraindication edges, not label text): measles, herpes simplex virus keratitis, varicella zoster infection, fungal infectious disease, dermatophytosis, pulmonary tuberculosis, parasitic infection, infectious disease, adrenocortical insufficiency, Addison disease, adrenal gland hyperfunction, Cushing syndrome, ocular hypertension, glaucoma, and several upper and lower respiratory tract, nasal cavity and paranasal sinus diseases.
- **Systemic effects**: the literature compiled for this report highlights HPA-axis suppression with intranasal corticosteroids.
- **Respiratory use**: pneumonia risk with inhaled corticosteroids in COPD requires patient selection and monitoring.

Please refer to the SmPC for label warnings, contraindications and drug interaction information, as none were available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
For atopic eczema, the prediction is supported only by a model score and a plausible class-level corticosteroid rationale. There are no trials, no efficacy literature, and no dermatologic formulation.

<!-- review:begin eu-lic-20261031-fluticasone_furoate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no trials, no efficacy literature, and no dermatologic formulation. The only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-fluticasone_furoate-1 -->

For reference, the **obstructive lung disease** prediction (L1) is backed by several completed Phase 3 trials and RCTs such as FULFIL, IMPACT and CAPTAIN. Those studies tested fluticasone furoate in fixed-dose combinations (with vilanterol and umeclidinium), so the contribution of fluticasone furoate alone is not isolated. It could be considered **Proceed with Guardrails** in a separate evaluation.

**To proceed, the following is needed:**
- Mechanism of action data (MOA)
- Label warnings and contraindications from the SmPC
- A dermatologic formulation and route-compatibility assessment, followed by preclinical and early clinical studies in atopic eczema
- For the respiratory indication: a plan to isolate the contribution of fluticasone furoate from the combination products, plus pneumonia-risk monitoring

<!-- review:begin eu-lic-20261031-fluticasone_furoate-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A dermatologic formulation and route-compatibility assessment, followed by preclinical and early clinical studies in atopic eczema / Verification of current product availability, since the only EU authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-fluticasone_furoate-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Verification of current product availability, since the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Avamys added as a quotation | Added a sourced section | [Avamys — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/avamys-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

