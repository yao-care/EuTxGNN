---
layout: default
title: Lapatinib
parent: AI Predictions (L5)
nav_order: 351
evidence_level: L5
indication_count: 1
monitor_inn: "Lapatinib"
predicted_indications: ["dermatofibrosarcoma protuberans"]
last_modified_at: 2026-12-25
description: "Lapatinib: predicted new indication dermatofibrosarcoma protuberans (evidence level L5). Approved use: Tyverb is indicated for the treatment of patients with breast cancer…"
---

# Lapatinib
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

## Lapatinib: EGFR/HER2 tyrosine kinase inhibitor → dermatofibrosarcoma protuberans
{: .text-alpha }

## One-Sentence Summary

Lapatinib is an oral kinase inhibitor that targets EGFR and HER2.
The TxGNN model predicts it may be relevant for **dermatofibrosarcoma protuberans**, with a score of **0.9930**.
There are currently **no clinical trials** and **no publications** supporting this direction, so this is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Tyverb is indicated for the treatment of patients with breast cancer, whose tumours overexpress HER2 (ErbB2):  in combination with capecitabine for patients with advanced or metastatic disease with progression following prior therapy, which must have included anthracyclines and taxanes and therapy w |
| Predicted New Indication | dermatofibrosarcoma protuberans |
| TxGNN Prediction Score | 0.9930 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lapatinib: "Lapatinib is a 4-anilinoquinazoline kinase inhibitor of the intracellular tyrosine kinase domains of both Epidermal Growth Factor Receptor (EGFR [ErbB1]) and of Human Epidermal Receptor Type 2 (HER2 [ErbB2]) receptors (estimated K i app values of 3nM and 13nM, respectively) with a dissociation half-life of greater than or equal to 300 minutes. Lapatinib inhibits ErbB-driven tumor cell growth in vitro and in various animal models." ([DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c), label version 2026-01-27; accessed 2026-11-19.) Lapatinib is known as an inhibitor of the EGFR and HER2 receptor tyrosine kinases.

Dermatofibrosarcoma protuberans is a soft-tissue sarcoma typically driven by the COL1A1-PDGFB fusion and downstream PDGFR signaling. The established targeted therapy is imatinib, which acts on PDGFR. Lapatinib has no established PDGFR activity, so the mechanistic link to this disease is weak. The high score therefore reflects a pattern found by the model rather than a mechanism supported by biological or clinical data. It should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000795 | Tyverb | lapatinib | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-lapatinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tyverb (EMA product number EMEA/H/C/000795), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Tyverb is indicated for the treatment of adult patients with breast cancer, whose tumours overexpress HER2 (ErbB2);
> • in combination with capecitabine for patients with advanced or metastatic disease with progression following prior therapy, which must have included anthracyclines and taxanes and therapy with trastuzumab in the metastatic setting (see section 5.1).

Source: [Tyverb — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tyverb-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000795; product information updated 06/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-lapatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions; liver function, cardiac function (including QT interval) and electrolytes are relevant given the safety signals below |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction databases. Major-level interactions include **loperamide** and **clarithromycin**. Moderate-level interactions include acid-suppressing drugs (famotidine, ranitidine, cimetidine, omeprazole, rabeprazole, dexlansoprazole), corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), aprepitant, pioglitazone, saxagliptin, and several laxatives or bowel-preparation agents (bisacodyl, picosulfuric acid, polyethylene glycol).
- **Conditions of concern from related drug-disease data**: long QT syndrome, familial long QT syndrome, torsades de pointes, liver failure, potassium deficiency, interstitial lung disease, drug-induced liver injury and heart failure. These are not taken from label text and must be checked against the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high score, but there are no clinical trials or publications for dermatofibrosarcoma protuberans, and the mechanistic link is weak because the disease is driven by PDGFR signaling, for which imatinib is the established therapy. Evidence is at level L5.

**To proceed, the following is needed:**
- Preclinical evidence (for example cell-line or xenograft data) that lapatinib acts on DFSP biology
- Detailed mechanism of action data and any evidence of PDGFR-pathway activity
- Warnings and contraindications from the SmPC, which are currently missing
- A comparison with imatinib as the standard targeted option
- A cardiac, hepatic and pulmonary safety review given the signals listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tyverb added as a quotation | Added a sourced section | [Tyverb — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tyverb-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

