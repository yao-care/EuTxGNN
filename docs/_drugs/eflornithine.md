---
layout: default
title: Eflornithine
parent: AI Predictions (L5)
nav_order: 209
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Eflornithine: predicted new indication Esotropia (evidence level L5). Approved use: Treatment of facial hirsutism in women"
monitor_inn: "Eflornithine"
predicted_indications: ["esotropia", "neurotrophic keratopathy"]
---

# Eflornithine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Eflornithine: From Facial Hirsutism to Esotropia
{: .text-alpha }

## One-Sentence Summary

Eflornithine was originally authorised in the EU for treating facial hirsutism in women (as Vaniqa).
The TxGNN model predicts it may be effective for **esotropia**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction. It rests on a TxGNN model (deep learning) score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of facial hirsutism in women |
| Predicted New Indication | Esotropia |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eflornithine: "Eflornithine is an irreversible inhibitor of the enzyme ornithine decarboxylase (ODC), the first and rate-limiting enzyme in the biosynthesis of polyamines and a transcriptional target of MYCN. Polyamines are involved in differentiation and proliferation of mammalian cells and are important for neoplastic transformation." ([DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5), label version 2026-03-26; accessed 2026-11-19.) From other pharmacology information, eflornithine is known to irreversibly inhibit ornithine decarboxylase (ODC, encoded by *ODC1*), the first enzyme in polyamine synthesis. This slows cell growth, which fits its use in reducing facial hair growth.

Esotropia is an eye-alignment disorder involving ocular motility and binocular vision. No plausible mechanistic link has been identified between polyamine depletion and its pathophysiology. The original indication (hair growth in the skin) and the predicted indication (eye misalignment) are also biologically unrelated.

The high score (0.9985) is therefore best treated as a statistical output of the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence of efficacy. Other top-ranked predictions show similar problems. One example is neurotrophic keratopathy (where ODC inhibition would be expected to impair epithelial repair). Among lower-ranked predictions, bovine trypanosomiasis is the only one with a biologically plausible rationale, because eflornithine is an established treatment for human African trypanosomiasis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000325 | Vaniqa | eflornithine | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-eflornithine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Vaniqa (EMA product number EMEA/H/C/000325), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of facial hirsutism in women.

Source: [Vaniqa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vaniqa-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000325; product information updated 27/11/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-eflornithine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (not from label text): exanthem and dermatitis.
- **Drug Interactions**: No drug-drug interactions were identified. The only record is the pharmacological target, ornithine decarboxylase (ODC1), which eflornithine inhibits.

Please refer to the SmPC for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The esotropia prediction has no supporting trials or literature and no plausible mechanistic link (Evidence Level L5).

<!-- review:begin eu-lic-20261031-eflornithine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The esotropia prediction has no supporting trials or literature and no plausible mechanistic link (Evidence Level L5). The only EU authorisation has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-eflornithine-1 -->

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking polyamine/ODC inhibition to ocular motility or binocular alignment, supported by preclinical data
- Mechanism of action data and SmPC warnings and contraindications to enable safety screening
- Assessment of the route of administration (the only approved product was topical, and no routes are specified for the new indication)
- Consideration of better-supported candidates from the same prediction list. Examples are trypanosomiasis-related indications (L4, preclinical evidence only) and oncology-related uses, which could be evaluated separately.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorisation has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Vaniqa added as a quotation | Added a sourced section | [Vaniqa — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/vaniqa-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

