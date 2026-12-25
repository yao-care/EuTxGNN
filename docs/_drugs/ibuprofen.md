---
layout: default
title: Ibuprofen
parent: AI Predictions (L5)
nav_order: 305
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Ibuprofen: predicted new indication Acromesomelic dysplasia, Hunter-Thompson type (evidence level L5). Approved use: Treatment of a haemodynamically significant patent ductus arteriosus…"
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Ibuprofen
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

## Ibuprofen: From Patent Ductus Arteriosus to Acromesomelic Dysplasia, Hunter-Thompson Type
{: .text-alpha }

## One-Sentence Summary

Ibuprofen was originally authorised in the EU to treat a haemodynamically significant patent ductus arteriosus in preterm newborn infants.
The TxGNN model predicts it may be effective for **acromesomelic dysplasia, Hunter-Thompson type**, a rare skeletal dysplasia.
However, **no clinical trials and no publications** currently support this prediction, so it rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of a haemodynamically significant patent ductus arteriosus in preterm newborn infants less than 34 weeks of gestational age |
| Predicted New Indication | Acromesomelic dysplasia, Hunter-Thompson type |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ibuprofen: "Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684), label version 2026-01-29; accessed 2026-11-19.) Ibuprofen is generally known as a non-selective COX inhibitor with anti-inflammatory and analgesic action. In the EU it was authorised for closing a patent ductus arteriosus in preterm infants.

Acromesomelic dysplasia, Hunter-Thompson type, is a rare skeletal dysplasia caused by loss-of-function mutations in CDMP1/GDF5, which disrupt cartilage and bone formation. COX inhibition does not address this GDF5/BMP signalling defect, so **no credible mechanistic link was identified**.

The very high TxGNN score is a TxGNN model (deep learning) prediction. It is most likely driven by network proximity rather than biology. The same applies to the other top-ranked predictions, which include brachyolmia, pseudoachondroplasia, myosclerosis, and WHIM syndrome. None has supporting clinical or literature evidence. At most, pseudoachondroplasia has a weak, purely symptomatic rationale (NSAIDs for joint pain), which would not be disease-modifying.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000549 | Pedea | Ibuprofen | Valid |
| EMEA/H/C/006129 | Vlustozik | Ibuprofen | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ibuprofen-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Pedea (EMA product number EMEA/H/C/000549), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of a haemodynamically significant patent ductus arteriosus in preterm newborn infants less than 34 weeks of gestational age.

Source: [Pedea — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pedea-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000549; product information updated 25/11/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ibuprofen-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease contraindication links, not label text): hypertension and hypotensive disorders, liver failure and liver disease, kidney disease, peptic ulcer disease, inflammatory bowel disease, thrombocytopenia, blood coagulation disease, stroke and cerebrovascular disorders, cerebral infarction, myocardial infarction, diabetes mellitus and diabetic ketoacidosis, hypothyroidism, epilepsy, COPD, systemic lupus erythematosus, and others.
- **Drug Interactions**: 100 interactions were recorded; the first 20 are listed in the compiled data.
  - **Major**: acetylsalicylic acid.
  - **Moderate**: corticosteroids (betamethasone, budesonide, dexamethasone, hydrocortisone), sulfonylureas (acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide), aprepitant, balsalazide, dexfenfluramine, fenfluramine, exenatide, kanamycin, levofloxacin.
  - **Minor**: famotidine, ranitidine, cimetidine.

Please refer to the SmPC for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no clinical trials or publications, no plausible mechanistic link to a GDF5-related skeletal disorder.

<!-- review:begin eu-lic-20261106-ibuprofen-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications, no plausible mechanistic link to a GDF5-related skeletal disorder, and both EU authorisations have been cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-ibuprofen-1 -->

**To proceed, the following is needed:**
- A credible mechanistic hypothesis connecting COX inhibition to the GDF5/BMP signalling defect, tested in preclinical models
- Mechanism of action data for ibuprofen
- EU label warnings and contraindications from the SmPC
- A safety assessment for the target population, taking into account the contraindication signals and interactions above
- Re-evaluation of other predicted indications only if supporting evidence appears

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and both EU authorisations have been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Pedea added as a quotation | Added a sourced section | [Pedea — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pedea-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

