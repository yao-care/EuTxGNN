---
layout: default
title: Pretomanid
parent: AI Predictions (L5)
nav_order: 499
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Pretomanid"
predicted_indications: ["candidiasis", "leprosy", "coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery"]
description: "Pretomanid: predicted new indication Candidiasis (evidence level L5). Approved use: Dovprela is indicated in combination with bedaquiline and linezolid…"
---

# Pretomanid
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Pretomanid: Candidiasis
{: .text-alpha }

## One-Sentence Summary

Pretomanid is an anti-tuberculosis drug, used in combination with bedaquiline and linezolid for extensively drug-resistant (XDR) or treatment-intolerant/nonresponsive multidrug-resistant (MDR) pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **candidiasis**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
This is a computational prediction only, and no mechanistic basis for antifungal activity has been identified.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dovprela is indicated in combination with bedaquiline and linezolid, in adults, for the treatment of pulmonary extensively drug resistant (XDR), or treatment-intolerant or nonresponsive multidrug-resistant (MDR) tuberculosis (TB). Consideration should be given to official guidance on the appropriate |
| Predicted New Indication | Candidiasis |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for pretomanid: "Pretomanid is a nitroimidazooxazine antimycobacterial drug. […] Pretomanid Tablet is a nitroimidazooxazine antimycobacterial drug. Pretomanid kills actively replicating M. tuberculosis by inhibiting mycolic acid biosynthesis, thereby blocking cell wall production. Under anaerobic conditions, against non-replicating bacteria, pretomanid acts as a respiratory poison following nitric oxide release." ([DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3), label version 2024-11-15; accessed 2026-11-19.) Pretomanid is a nitroimidazooxazine prodrug. It is activated in *Mycobacterium tuberculosis* by the F420-dependent enzyme Ddn (deazaflavin-dependent nitroreductase). Once activated, it is thought to release nitric oxide (respiratory poisoning) and to inhibit mycolic acid synthesis.

This mechanism does not support the prediction. Fungi such as *Candida* lack the mycobacterial activation pathway and mycolic acid synthesis, so antifungal activity is not expected. The very high TxGNN score (0.9969) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis only, and the report found no trials or literature to support it.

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
| EMEA/H/C/005167 | Dovprela | pretomanid | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-pretomanid-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dovprela (previously Pretomanid FGK) (EMA product number EMEA/H/C/005167), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Dovprela is indicated in combination with bedaquiline, linezolid and moxifloxacin for the treatment of
> − adults with pulmonary tuberculosis (TB) due to Mycobacterium tuberculosis resistant to rifampicin, with or without resistance to isoniazid.

Source: [Dovprela (previously Pretomanid FGK) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dovprela-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005167; product information updated 14/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pretomanid-1 -->

## Safety Considerations

- **Drug Interactions**: 14 interactions were recorded. Major-level interactions are listed with:
  - Dexamethasone
  - Lumacaftor
  - Apalutamide
  - Dabrafenib
  - Mitotane
  - Lorlatinib
  - Enzalutamide

  Moderate-level interactions are listed with empagliflozin, sitagliptin, somatotropin, somatrem, baricitinib, clofarabine and methotrexate.

Warnings and contraindications from the product information were not available. Please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is based on the model score alone. There are no clinical trials or literature, and pretomanid's mechanism, which depends on a mycobacterial activation pathway, gives no reason to expect antifungal activity.

<!-- review:begin eu-lic-20261106-pretomanid-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or literature, and pretomanid's mechanism, which depends on a mycobacterial activation pathway, gives no reason to expect antifungal activity. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pretomanid-1 -->

**To proceed, the following is needed:**
- In vitro antifungal susceptibility testing against *Candida* species as a first step
- Evidence that fungi have a pathway able to activate pretomanid
- Mechanism of action data and the product information warnings and contraindications (SmPC)

<!-- review:begin eu-lic-20261106-pretomanid-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Mechanism of action data and the product information warnings and contraindications (SmPC) / Clarification of the status of the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pretomanid-2 -->

---

### Note on Other Predictions

Other predictions were also reviewed for context. All are Hold:

- **Leprosy** (0.9927): plausible in principle because of the biological relation between mycobacteria, but none of the retrieved publications addresses leprosy, and no leprosy-specific evidence was found.
- Drug interactions with antiretrovirals are a relevant consideration.
- **Cardiac conditions, thrombocytopenia, oral candidiasis and fascioliasis**: no plausible mechanistic link.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the status of the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dovprela (previously Pretomanid FGK) added as a quotation | Added a sourced section | [Dovprela (previously Pretomanid FGK) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dovprela-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

