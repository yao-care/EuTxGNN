---
layout: default
title: Rotigotine
parent: AI Predictions (L5)
nav_order: 538
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rotigotine: predicted new indication Attention deficit-hyperactivity disorder (evidence level L5). Approved use: Parkinson's disease (early to late stage…"
monitor_inn: "Rotigotine"
predicted_indications: ["attention deficit-hyperactivity disorder", "schizophrenia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "faciodigitogenital syndrome", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "myopia X-linked", "atypical glycine encephalopathy", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited"]
---

# Rotigotine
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

## Rotigotine: From Parkinson's Disease to Attention Deficit-Hyperactivity Disorder
{: .text-alpha }

## One-Sentence Summary

Rotigotine is a dopamine agonist originally authorised in the EU for Parkinson's disease and moderate to severe restless-legs syndrome.
The TxGNN model predicts it may be effective for **attention deficit-hyperactivity disorder (ADHD)**, but there are currently **no registered clinical trials** and only **3 indirect publications** (mostly about restless-legs syndrome and receptor pharmacology) supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson's disease (early to late stage, as monotherapy or with levodopa); moderate to severe idiopathic restless-legs syndrome in adults |
| Predicted New Indication | Attention deficit-hyperactivity disorder |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 (model prediction with no direct studies; the data compiled for this report lists L4 because of the mechanistic papers) |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Rotigotine is a non-ergolinic dopamine agonist. It acts on dopamine receptors D1 to D5, with highest affinity at D3, D2 and D1, and has additional activity at 5-HT1A and alpha2B adrenoceptors. Its mechanism of action data are otherwise incomplete in the data compiled for this report.

Dopaminergic and noradrenergic dysregulation is central to ADHD. A study of dopamine D4 receptor and alpha2A adrenoceptor heteromers supports biological plausibility at the receptor level. Pediatric restless-legs syndrome, which rotigotine treats in adults, is also frequently comorbid with ADHD.

However, the retrieved literature is mostly about restless-legs syndrome and receptor pharmacology, not about rotigotine treating ADHD. The very high TxGNN score reflects a network-based prediction and is not clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18656214](https://pubmed.ncbi.nlm.nih.gov/18656214/) | 2008 | Review | Revue neurologique | Overview of restless-legs syndrome: clinical features, prevalence of 2-3% in Western countries |
| [21476956](https://pubmed.ncbi.nlm.nih.gov/21476956/) | 2011 | Review | Current Pharmaceutical Design | Review of restless legs syndrome in children and its pharmacological options |
| [34182128](https://pubmed.ncbi.nlm.nih.gov/34182128/) | 2021 | Preclinical/Mechanistic | Pharmacological Research | Dopamine D4 receptor variants and alpha2A adrenoceptors form heteromers; relevant to ADHD and impulse-control disorders |

None of these studies tested rotigotine in ADHD.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000626 | Neupro | rotigotine | Valid |
| EMEA/H/C/002380 | Leganto | rotigotine | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-rotigotine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Neupro (EMA product number EMEA/H/C/000626), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Neupro is indicated for the symptomatic treatment of moderate to severe idiopathic Restless Legs Syndrome (RLS) in adults.

Source: [Neupro — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/neupro-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000626; product information updated 07/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-rotigotine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease links, not label text): hypertensive disorder, hypertension, multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, drug-induced dyskinesia.
- **Drug Interactions**: 51 interactions were identified, all of the ones listed being moderate. Main examples include:
  - Opioids and related agents: morphine, codeine, opium, difenoxin, diphenoxylate
  - Cannabinoids: dronabinol, nabilone
  - Sedating antihistamines: promethazine, chlorpheniramine, cetirizine, brompheniramine, carbinoxamine, clemastine, azelastine (nasal)
  - Others: metoclopramide, dextromethorphan, sibutramine, ethanol, ioflupane I-123

Label warnings and contraindications were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The ADHD prediction rests on a network-based score and indirect receptor-level and restless-legs literature. There are no clinical trials and no rotigotine-specific ADHD data.

<!-- review:begin eu-lic-20261106-rotigotine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials and no rotigotine-specific ADHD data. Rotigotine's EU authorisation is also cancelled in the data compiled for this report." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-rotigotine-1 -->

**To proceed, the following is needed:**
- Rotigotine-specific preclinical or clinical studies in ADHD
- Complete mechanism of action data
- Label warnings and contraindications from the SmPC, which are required before safety screening
- Confirmation of the current EU authorisation status and available formulations (transdermal use in children has not been addressed)
- Other predicted indications are weaker: schizophrenia has indirect class-level evidence only and carries a risk of worsening psychosis, and the remaining predictions (ranks 3-10) have no trial or literature support.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Rotigotine's EU authorisation is also cancelled in the data compiled for this report" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Neupro added as a quotation | Added a sourced section | [Neupro — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/neupro-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

