---
layout: default
title: Inotersen
parent: AI Predictions (L5)
nav_order: 322
drugbank_id: DB14713
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Inotersen: predicted new indication Acute intermittent porphyria (evidence level L5). Approved use: Treatment of stage 1 or stage 2 polyneuropathy in adult patients with…"
monitor_inn: "Inotersen"
predicted_indications: ["acute intermittent porphyria", "appendicitis", "IgG4-related pachymeningitis", "IgG4-related retroperitoneal fibrosis", "non-infectious meningitis", "peritonitis", "infectious meningitis", "IgG4-related mesenteritis", "IgG4-related mediastinitis", "eosinophilic angiocentric fibrosis"]
---

# Inotersen
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Inotersen: From Hereditary Transthyretin Amyloidosis Polyneuropathy to Acute Intermittent Porphyria
{: .text-alpha }

## One-Sentence Summary

Inotersen was originally used to treat polyneuropathy in adults with hereditary transthyretin amyloidosis (hATTR).
The TxGNN model predicts it may be effective for **acute intermittent porphyria**, but there are currently **0 registered clinical trials** and only **1 review article** behind this prediction. The evidence is essentially a computational prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of stage 1 or stage 2 polyneuropathy in adult patients with hereditary transthyretin amyloidosis (hATTR) |
| Predicted New Indication | Acute intermittent porphyria |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of inotersen as: Transthyretin mRNA antisense inhibitor ([ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537), CC BY-SA 3.0; accessed 2026-12-01.) Inotersen is an antisense oligonucleotide that targets transthyretin (TTR) messenger RNA, reducing production of the TTR protein. This is the mechanism through which it treats hATTR polyneuropathy.

The link to acute intermittent porphyria (AIP) is only indirect. Both conditions can cause peripheral neuropathy, and the one retrieved publication is a review of genetic neuromuscular disorders and oligonucleotide-based therapies. Nothing in the data shows that lowering TTR affects heme biosynthesis or porphyria attacks. The very high TxGNN score is a computational output and should not be read as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30847674](https://pubmed.ncbi.nlm.nih.gov/30847674/) | 2019 | Review | Neurological Sciences | Review of genetic neuromuscular disorders and new therapies for peripheral neuropathies, including hATTR. It does not directly show benefit in acute intermittent porphyria. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004782 | Tegsedi | inotersen sodium | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-inotersen-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tegsedi (EMA product number EMEA/H/C/004782), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Tegsedi is indicated for the treatment of stage 1 or stage 2 polyneuropathy in adult patients with hereditary transthyretin amyloidosis (hATTR).

Source: [Tegsedi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tegsedi-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004782; product information updated 04/06/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-inotersen-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: Thrombocytopenia and glomerulonephritis are recorded as contraindicated diseases in the TxGNN knowledge graph (PrimeKG).
- **Drug Interactions**: 100 interactions were found in total. The main ones listed are:
  - **Major**: Amphotericin B (including lipid complex, cholesteryl sulfate and liposomal forms), mesalazine, acetylsalicylic acid, balsalazide, olsalazine, sulfasalazine, vancomycin, kanamycin, neomycin, streptomycin, polymyxin B, iothalamic acid
  - **Moderate**: Dexfenfluramine, fenfluramine, exenatide, naltrexone, sibutramine

Please refer to the SmPC for the full label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials, and the only publication is a general review with no direct link to acute intermittent porphyria. The prediction should stay at the research-question stage.

<!-- review:begin eu-lic-20261031-inotersen-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, and the only publication is a general review with no direct link to acute intermittent porphyria. The mechanism is not supported, and the only EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-inotersen-1 -->

**To proceed, the following is needed:**
- Label warnings and contraindications from the EMA package insert, which are currently missing and block safety screening
- Detailed mechanism-of-action data
- Preclinical evidence on whether TTR knockdown affects heme biosynthesis or porphyria attacks
- A safety review for thrombocytopenia and glomerulonephritis, which are flagged as contraindicated in the knowledge graph

<!-- review:begin eu-lic-20261106-inotersen-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A safety review for thrombocytopenia and glomerulonephritis, which are flagged as contraindicated in the knowledge graph / Clarification of why the EU authorization was cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-inotersen-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The mechanism is not supported, and the only EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of why the EU authorization was cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Detailed mechanism-of-action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tegsedi added as a quotation | Added a sourced section | [Tegsedi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tegsedi-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

