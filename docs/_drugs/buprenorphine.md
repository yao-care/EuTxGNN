---
layout: default
title: Buprenorphine
parent: AI Predictions (L5)
nav_order: 113
drugbank_id: DB00921
evidence_level: L5
indication_count: 6
monitor_inn: "Buprenorphine"
predicted_indications: ["acute intermittent porphyria", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "continuous spikes and waves during sleep", "benign shuddering attacks", "extrapyramidal and movement disease"]
last_modified_at: 2026-12-25
description: "Buprenorphine: predicted new indication acute intermittent porphyria (evidence level L5). Approved use: Treatment of opioid dependence within a framework of medical…"
---

# Buprenorphine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Buprenorphine: Opioid receptor partial agonist → acute intermittent porphyria
{: .text-alpha }

## One-Sentence Summary

Buprenorphine is a partial opioid receptor agonist used in opioid dependence treatment.
The TxGNN model predicts it may be relevant to **acute intermittent porphyria**, but there are **no registered clinical trials** and only **1 publication** (a 1993 anesthetic case report) linked to this prediction, so the evidence is very limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of opioid dependence within a framework of medical, social and psychological treatment. Treatment is intended for use in adults and adolescents aged 16 years or over.; Substitution treatment of opioid drug dependence, within a comprehensive therapeutic monitoring framework of medical, soci |
| Predicted New Indication | acute intermittent porphyria |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 5) |
| Number of Authorizations | 5 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for buprenorphine: "SUBLOCADE Injection contains buprenorphine. Buprenorphine is a partial agonist at the mu- opioid receptor and an antagonist at the kappa-opioid receptor." ([DailyMed: Sublocade (buprenorphine) prescribing information, Indivior Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6189fb21-9432-45f8-8481-0bfaf3ccde95), label version 2026-07-27; accessed 2026-11-19.) Buprenorphine is known as a partial agonist at the mu-opioid receptor, and its use in opioid dependence is established in the EU licence records compiled for this report.

No credible mechanistic link to acute intermittent porphyria could be established. The only publication retrieved is a 1993 report on anesthetic management of a patient who had porphyria. It describes perioperative care, not a therapeutic benefit of buprenorphine, and it does not directly study buprenorphine as a treatment for the disease. The high TxGNN score is therefore not backed by clinical or mechanistic evidence, and the evidence level is L5 (model prediction only).

Whether buprenorphine is safe in porphyria has also not been addressed in the data compiled here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8301837](https://pubmed.ncbi.nlm.nih.gov/8301837/) | 1993 | Case report | Masui (Japanese journal of anesthesiology) | Anesthetic management of a woman with suspected acute intermittent porphyria undergoing surgery for ovarian tumor; no evidence of therapeutic effect of buprenorphine |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004651 | Buvidal | buprenorphine | Valid |
| EMEA/H/C/006188 | Buprenorphine Neuraxpharm | buprenorphine hydrochloride | Valid |
| EMEA/H/C/004407 | Zubsolv | buprenorphine hydrochloride; naloxone hydrochloride dihydrate | Valid |
| EMEA/H/C/004743 | Sixmo | buprenorphine hydrochloride | Withdrawn |
| EMEA/H/C/000697 | Suboxone | buprenorphine; naloxone | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-buprenorphine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Buprenorphine Neuraxpharm (EMA product number EMEA/H/C/006188), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Substitution treatment of opioid drug dependence, within a comprehensive therapeutic monitoring framework of medical, social and psychological treatment.

Source: [Buprenorphine Neuraxpharm — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/buprenorphine-neuraxpharm-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006188; product information updated 16/05/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-buprenorphine-1 -->

## Safety Considerations

- **Contraindication-type relations in the data (not label text)**: Conditions flagged include long QT syndrome and torsades de pointes, respiratory failure, chronic obstructive pulmonary disease, liver disease, paralytic ileus and intestinal obstruction, adrenocortical insufficiency, hypothyroidism, benign prostatic hyperplasia, intracranial hypertension, and orthostatic hypotension. These need confirmation against the SmPC.
- **Drug Interactions**: 100 interactions were found. Major-level examples include morphine, bupropion, alvimopan, cisapride and dolasetron. Moderate-level examples include famotidine, loperamide, atropine, dexamethasone, clarithromycin and cimetidine.

Please refer to the SmPC for official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials and only a single case report on anesthetic management, with no direct study of buprenorphine for acute intermittent porphyria. The evidence does not justify moving forward.

**To proceed, the following is needed:**
- Direct clinical or preclinical studies of buprenorphine in acute intermittent porphyria
- Mechanism of action data and a plausible mechanistic rationale
- A porphyria-specific safety review (including porphyrinogenicity) based on the SmPC
- Review of the interaction and contraindication signals listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sublocade (buprenorphine) prescribing information, Indivior Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6189fb21-9432-45f8-8481-0bfaf3ccde95) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Buprenorphine Neuraxpharm added as a quotation | Added a sourced section | [Buprenorphine Neuraxpharm — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/buprenorphine-neuraxpharm-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

