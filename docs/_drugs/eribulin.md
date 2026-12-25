---
layout: default
title: Eribulin
parent: AI Predictions (L5)
nav_order: 238
drugbank_id: DB08871
evidence_level: L5
indication_count: 9
monitor_inn: "Eribulin"
predicted_indications: ["autosomal recessive familial Mediterranean fever", "dermatofibrosarcoma protuberans", "pleural mesothelioma", "malignant peritoneal mesothelioma", "pleural adenomatoid tumor", "pleural biphasic mesothelioma", "fibroblastic neoplasm", "pleural epithelioid mesothelioma", "heart fibrosarcoma"]
last_modified_at: 2026-12-25
description: "Eribulin: predicted new indication autosomal recessive familial Mediterranean fever (evidence level L5). Approved use: Eribulin Baxter is indicated for the treatment of adult patients with…"
---

# Eribulin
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

## Eribulin: microtubule dynamics inhibitor → autosomal recessive familial Mediterranean fever (autosomal recessive familial Mediterranean fever)
{: .text-alpha }

## One-Sentence Summary

Eribulin is a microtubule dynamics inhibitor used as an anticancer chemotherapy.
The TxGNN model predicts it may be effective for **autosomal recessive familial Mediterranean fever** (autosomal recessive familial Mediterranean fever), but the data compiled for this report contain **0 clinical trials** and **0 publications** for this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Eribulin Baxter is indicated for the treatment of adult patients with locally advanced or metastatic breast cancer who have progressed after at least one chemotherapeutic regimen for advanced disease. Prior therapy should have included an anthracycline and a taxane in either the adjuvant or metastat |
| Predicted New Indication | autosomal recessive familial Mediterranean fever (autosomal recessive familial Mediterranean fever) |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eribulin: "Eribulin inhibits the growth phase of microtubules without affecting the shortening phase and sequesters tubulin into nonproductive aggregates. Eribulin exerts its effects via a tubulin-based antimitotic mechanism leading to G 2 /M cell-cycle block, disruption of mitotic spindles, and, ultimately, apoptotic cell death after prolonged mitotic blockage." ([DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822), label version 2025-11-07; accessed 2026-11-19.) Eribulin is known as a microtubule dynamics inhibitor, a cytotoxic mechanism that blocks cell division.

Familial Mediterranean fever is a chronic autoinflammatory disease driven by dysregulation of the pyrin inflammasome (MEFV gene), not by uncontrolled cell growth. Another microtubule-targeting drug, colchicine, is used in this disease, which gives a loose conceptual link. However, colchicine acts through a different mechanism and does not validate eribulin. A cytotoxic chemotherapy is also unlikely to be appropriate for a chronic non-malignant condition. The very high score (0.9982) should be read as a model signal only, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002084 | Halaven | Eribulin | Valid |
| EMEA/H/C/006134 | Mevlyq | Eribulin mesylate | Valid |
| EMEA/H/C/006191 | Eribulin Baxter | Eribulin mesylate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-eribulin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Eribulin Baxter (EMA product number EMEA/H/C/006191), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Eribulin Baxter is indicated for the treatment of adult patients with locally advanced or metastatic breast cancer who have progressed after at least one chemotherapeutic regimen for advanced disease (see section 5.1). Prior therapy should have included an anthracycline and a taxane in either the adjuvant or metastatic setting unless patients were not suitable for these treatments.

Source: [Eribulin Baxter — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/eribulin-baxter-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006191; product information updated 24/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-eribulin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (microtubule dynamics inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Complete blood count, liver and renal function; please also refer to the SmPC |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Conditions flagged as contraindication-related in the data compiled for this report (not label text):** long QT syndrome (including familial), thrombocytopenia, potassium deficiency, neutropenia, agranulocytosis, peripheral neuropathy and other peripheral nervous system disease, constipation.
- **Drug Interactions:** 100 interactions were found. Major-level ones include **dolasetron** and **cisapride**. Moderate-level examples include famotidine, loperamide, bisacodyl, clarithromycin, levofloxacin, metronidazole, ondansetron, palonosetron, rosuvastatin and simvastatin. Several of these (for example antiemetics, macrolides and fluoroquinolones) are relevant to QT prolongation, which fits the long QT flag above.

For full warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has the highest score but no trials or publications support it, so the evidence level is L5. The disease is a chronic non-malignant autoinflammatory condition, and the mechanism differs from eribulin's cytotoxic action. Eribulin's safety profile (myelosuppression, neuropathy, QT concerns) makes use in such a condition hard to justify without supporting data.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking eribulin to pyrin inflammasome-driven inflammation
- A systematic literature search for eribulin in familial Mediterranean fever
- Detailed mechanism-of-action data and parsed SmPC warnings and contraindications
- A risk-benefit assessment against established treatments such as colchicine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for eribulin are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Eribulin Baxter added as a quotation | Added a sourced section | [Eribulin Baxter — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/eribulin-baxter-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

