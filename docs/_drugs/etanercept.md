---
layout: default
title: Etanercept
parent: AI Predictions (L5)
nav_order: 245
evidence_level: L5
indication_count: 3
monitor_inn: "Etanercept"
predicted_indications: ["hypermobility of coccyx", "Kummell disease", "vertebral disease"]
last_modified_at: 2026-12-25
description: "Etanercept: predicted new indication hypermobility of coccyx (evidence level L5). Approved use: Rheumatoid arthritis Enbrel in combination with methotrexate is indic…"
---

# Etanercept
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Etanercept: TNF-blocking fusion protein → hypermobility of coccyx
{: .text-alpha }

## One-Sentence Summary

Etanercept is a soluble TNF receptor fusion protein that blocks tumour necrosis factor, and it has been authorised in the EU in several products (current status: see the Quick Overview and the table under EU Market Information). The TxGNN model predicts it may be effective for **hypermobility of coccyx**. **No clinical trials** and **no publications** currently support this direction, so it is a computational prediction only.

<!-- review:begin eu-lic-20261201e-etanercept-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and it is marketed in the EU in several products." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-etanercept-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis Enbrel in combination with methotrexate is indicated for the treatment of moderate to severe active rheumatoid arthritis in adults when the response to disease-modifying antirheumatic drugs, including methotrexate (unless contraindicated), has been inadequate. Enbrel can be give |
| Predicted New Indication | hypermobility of coccyx |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 5 of 6) |
| Number of Authorizations | 6 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for etanercept: "TNF is a naturally occurring cytokine that is involved in normal inflammatory and immune responses. It plays an important role in the inflammatory processes of RA, polyarticular JIA, PsA, and AS and the resulting joint pathology. […] Etanercept is a dimeric soluble form of the p75 TNF receptor that can bind TNF molecules." ([DailyMed: Enbrel (etanercept) prescribing information, Immunex Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a002b40c-097d-47a5-957f-7a7b1807af7f), label version 2026-05-11; accessed 2026-11-19.) Etanercept is a soluble TNF receptor fusion protein, so it acts by neutralising TNF, a cytokine that drives inflammation.

Hypermobility of the coccyx is primarily a mechanical or structural problem of the tailbone joint, not a TNF-driven inflammatory disease. The data compiled for this report show no clear TNF-mediated mechanism that would link it to etanercept. The high TxGNN score therefore reflects a pattern in the model's network, not a biological rationale, and it should not be read as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin eu-lic-20261106-etanercept-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All four are single-ingredient etanercept products (the originator and biosimilars)." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-etanercept-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000262 | Enbrel | etanercept | Valid |
| EMEA/H/C/004007 | Benepali | etanercept | Valid |
| EMEA/H/C/004192 | Erelzi | etanercept | Valid |
| EMEA/H/C/004711 | Nepexto | etanercept | Valid |
| EMEA/H/C/006738 | Fubelv |  | Valid |
| EMEA/H/C/004167 | Lifmior | etanercept | Lapsed |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-etanercept-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Benepali (EMA product number EMEA/H/C/004007), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Rheumatoid arthritis
> Benepali in combination with methotrexate is indicated for the treatment of moderate to severe active rheumatoid arthritis in adults when the response to disease-modifying antirheumatic drugs, including methotrexate (unless contraindicated), has been inadequate.

Source: [Benepali — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/benepali-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004007; product information updated 01/12/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-etanercept-1 -->

## Safety Considerations

Detailed label warnings and contraindications are not available in the data compiled for this report. Please refer to the SmPC for these.

**Drug Interactions** (100 interactions recorded; main ones shown):
- **Major:** corticosteroids (hydrocortisone, triamcinolone including the ophthalmic form, dexamethasone, betamethasone, budesonide, prednisone, prednisolone), deferiprone, and radiopharmaceuticals (iobenguane I-131, ibritumomab tiuxetan, tositumomab and tositumomab I-131).
- **Moderate:** metronidazole, tinidazole, rosuvastatin, simvastatin.
- **Minor:** zinc salts (sulfate, acetate, gluconate).

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (0.9963). No trials or publications address this condition, and there is no plausible TNF-driven mechanism for a mechanical or structural disorder of the coccyx.

**To proceed, the following is needed:**
- Any clinical or preclinical evidence studying etanercept in coccygeal hypermobility or related coccyx disorders
- A plausible mechanistic hypothesis linking TNF inhibition to the condition
- Mechanism-of-action data and SmPC safety information (warnings and contraindications) for review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All four are single-ingredient etanercept products (the originator and biosimilars)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Enbrel (etanercept) prescribing information, Immunex Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a002b40c-097d-47a5-957f-7a7b1807af7f) |
| 2026-12-01 | "and it is marketed in the EU in several products." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Benepali added as a quotation | Added a sourced section | [Benepali — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/benepali-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

