---
layout: default
title: Pentosan Polysulfate
parent: AI Predictions (L5)
nav_order: 480
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Pentosan polysulfate"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease"]
description: "Pentosan Polysulfate: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Elmiron is indicated for the treatment of bladder pain syndrome chara…"
---

# Pentosan Polysulfate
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

## Pentosan Polysulfate: Primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Pentosan polysulfate is a heparin-like sulfated polysaccharide, originally authorised in the EU for bladder pain syndrome (Elmiron).
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials and no publications** currently support this prediction, and the drug's anticoagulant properties raise a bleeding-risk concern in this setting.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Elmiron is indicated for the treatment of bladder pain syndrome characterized by either glomerulations or Hunner’s lesions in adults with moderate to severe pain, urgency and frequency of micturition. |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for pentosan polysulfate: "The mechanism of action of pentosan polysulfate sodium in interstitial cystitis is not known." ([DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593), label version 2024-09-18; accessed 2026-11-19.) Based on known information, pentosan polysulfate is a heparin-like sulfated polysaccharide with weak anticoagulant and antiplatelet-related activity. Its efficacy in bladder pain syndrome was the basis of its EU authorisation.

The prediction is not mechanistically convincing. Primary release disorder of platelets involves a defect in platelet granule release, and there is no evidence that pentosan polysulfate corrects it. Its anticoagulant effect could instead worsen bleeding in a platelet function disorder. The high score (0.9971) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological or clinical evidence.

The other top-ranked predictions are also platelet or bleeding disorders (Glanzmann thrombasthenia, pseudo-von Willebrand disease, fetal and neonatal alloimmune thrombocytopenia, and others). All are also supported by model prediction only. That evidence is preliminary and sits outside the primary prediction evaluated here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the primary predicted indication.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004246 | Elmiron | pentosan polysulfate sodium | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-pentosan_polysulfate-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Elmiron (EMA product number EMEA/H/C/004246), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> elmiron is indicated for the treatment of bladder pain syndrome characterized by either glomerulations or Hunner’s lesions in adults with moderate to severe pain, urgency and frequency of micturition (see section 4.4).

Source: [Elmiron — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/elmiron-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004246; product information updated 04/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pentosan_polysulfate-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from drug-disease relationships in the TxGNN knowledge graph, not from label text): liver disease, gallbladder disease, thrombocytopenia, blood coagulation disease, hemophilia, and heparin-induced thrombocytopenia.
- **Drug Interactions**: 58 interactions were identified, and the 20 listed in the data are all rated Moderate. They are mainly antithrombotic, anticoagulant or antiplatelet agents, which carry additive bleeding risk. Examples include acetylsalicylic acid, warfarin, apixaban, edoxaban, clopidogrel, dalteparin, alteplase, abciximab, cilostazol and dipyridamole.
- **Bleeding and immune thrombocytopenia**: Pentosan polysulfate has been reported to trigger a heparin-induced-thrombocytopenia-like immune reaction. The knowledge graph also lists thrombocytopenia and coagulation disorders as contraindications. This is a direct concern for a platelet or bleeding disorder indication.

Official label warnings and contraindications were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (L5). There are no clinical trials and no supporting literature, and no plausible mechanism. The drug's anticoagulant activity and its association with HIT-like thrombocytopenia argue against use in platelet or bleeding disorders.

<!-- review:begin eu-lic-20261031-pentosan_polysulfate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The drug's anticoagulant activity and its association with HIT-like thrombocytopenia argue against use in platelet or bleeding disorders. In addition, the only EU authorisation is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-pentosan_polysulfate-1 -->

**To proceed, the following is needed:**
- Label warnings and contraindications from the EMA package insert, which are currently missing and block safety screening
- Detailed mechanism of action data
- Preclinical data showing any effect on platelet granule release
- A bleeding-risk assessment for patients with platelet function disorders

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorisation is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Elmiron added as a quotation | Added a sourced section | [Elmiron — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/elmiron-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

