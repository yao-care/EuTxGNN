---
layout: default
title: Olopatadine
parent: AI Predictions (L5)
nav_order: 446
drugbank_id: DB00768
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Olopatadine: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Treatment of ocular signs and symptoms of seasonal allergic conjuncti…"
monitor_inn: "Olopatadine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Olopatadine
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

## Olopatadine: From Seasonal Allergic Conjunctivitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Olopatadine is a histamine H1 antagonist and mast cell stabilizer, originally used to treat the ocular signs and symptoms of seasonal allergic conjunctivitis.
The TxGNN model predicts it may be effective for **rosacea conjunctivitis**,
but there are currently **0 clinical trials** and **0 publications** directly supporting this prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of ocular signs and symptoms of seasonal allergic conjunctivitis |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Olopatadine is a histamine H1 antagonist and mast cell stabilizer. It is approved for allergic conjunctivitis, where it relieves itching and redness caused by histamine release. This description reflects general pharmacological knowledge about the drug class. According to the Mechanism of Action section of the US FDA-approved prescribing information for olopatadine: "Olopatadine is a histamine H 1 receptor antagonist. The antihistaminic activity of olopatadine has been documented in isolated tissues, animal models, and humans." ([DailyMed: olopatadine hydrochloride prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3aa27224-7b72-38eb-0c21-b8d73525ee85), label version 2026-09-15; accessed 2026-11-19.)

Ocular rosacea is a different disease from allergic conjunctivitis. It is driven mainly by meibomian gland dysfunction, inflammation and microbial or Demodex factors. Antihistamine activity may relieve some symptoms such as itch and redness, but it is unlikely to address the underlying cause.

The high TxGNN score (0.9941) is a computational prediction only. No clinical trials or literature support it, so the mechanistic link should be treated as speculative.

Other predicted indications were also reviewed. All are conjunctival or ocular surface conditions, and none has direct clinical evidence for olopatadine:

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature is available for the top-ranked prediction (rosacea conjunctivitis). Two papers were retrieved for lower-ranked predictions. Neither evaluates olopatadine as a treatment for the predicted condition.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22606467](https://pubmed.ncbi.nlm.nih.gov/22606467/) | 2011 | Case report | Case Reports in Ophthalmological Medicine | Limbitis secondary to autologous serum eye drops in a patient with atopic keratoconjunctivitis; olopatadine 0.2% was part of her background therapy |
| [34029500](https://pubmed.ncbi.nlm.nih.gov/34029500/) | 2021 | Preclinical/Mechanistic study | Current Eye Research | Allergic conjunctivitis induced by Acanthamoeba excretory-secretory protein; assessed resolvin D1 and antiallergic agents |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000407 | Opatanol | olopatadine hydrochloride | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-olopatadine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Opatanol (EMA product number EMEA/H/C/000407), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of ocular signs and symptoms of seasonal allergic conjunctivitis.

Source: [Opatanol — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/opatanol-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000407; product information updated 22/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-olopatadine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from the TxGNN knowledge graph, not from label text): lower respiratory tract disease, paranasal sinus disease, nasal cavity disease, upper respiratory tract disease.
- **Drug Interactions**: 100 potential interactions were identified, all with an unclassified severity level. Examples include pantoprazole, doxycycline, clotrimazole, metformin, omeprazole, lansoprazole, cimetidine, triamcinolone, prednisone and simvastatin. Clinical significance has not been established.

Please refer to the SmPC for warnings and contraindications from the product label.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for rosacea conjunctivitis is supported only by the model score, with no clinical trials or literature. The mechanism of ocular rosacea (gland dysfunction, inflammation, microbial factors) is only partly addressed by antihistamine activity.

<!-- review:begin eu-lic-20261031-olopatadine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanism of ocular rosacea (gland dysfunction, inflammation, microbial factors) is only partly addressed by antihistamine activity. The only EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-olopatadine-1 -->

**To proceed, the following is needed:**
- Label warnings and contraindications from the EMA package insert, which are currently missing
- Detailed mechanism of action data (MOA)
- Preclinical or clinical studies of olopatadine in ocular rosacea, at least for symptom relief such as itch and redness
- Clarification of available formulations and routes
- Review of the knowledge-graph respiratory contraindication signals, and of the interaction severity for the listed drugs

<!-- review:begin eu-lic-20261106-olopatadine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and of available formulations and routes" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-olopatadine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "of the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description reflects general pharmacological knowledge about the drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: olopatadine hydrochloride prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3aa27224-7b72-38eb-0c21-b8d73525ee85) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Opatanol added as a quotation | Added a sourced section | [Opatanol — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/opatanol-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

