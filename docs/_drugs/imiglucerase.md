---
layout: default
title: Imiglucerase
parent: AI Predictions (L5)
nav_order: 314
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Imiglucerase: predicted new indication Hurler syndrome (evidence level L5). Approved use: Long-term enzyme replacement therapy for non-neuronopathic (Type 1) o…"
monitor_inn: "Imiglucerase"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
---

# Imiglucerase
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

## Imiglucerase: From Gaucher Disease to Hurler Syndrome
{: .text-alpha }

## One-Sentence Summary

Imiglucerase is a recombinant form of the enzyme glucocerebrosidase, originally used as long-term enzyme replacement therapy for Gaucher disease (Type 1 and chronic neuronopathic Type 3).
The TxGNN model predicts it may be effective for **Hurler syndrome**, but **no clinical trials** and only **1 general review article** support this direction, and that review does not test imiglucerase in this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Long-term enzyme replacement therapy for non-neuronopathic (Type 1) or chronic neuronopathic (Type 3) Gaucher disease with clinically significant non-neurological manifestations (anaemia, thrombocytopenia, bone disease, hepatomegaly or splenomegaly) |
| Predicted New Indication | Hurler syndrome |
| TxGNN Prediction Score | 0.9952 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imiglucerase: "Gaucher disease is characterized by a deficiency of β-glucocerebrosidase activity, which results in accumulation of glucocerebroside in various tissues including liver, spleen, and bone marrow. The mannose sugars on imiglucerase mediate binding to and internalization by cells including macrophages." ([DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38), label version 2026-08-27; accessed 2026-11-19.) Based on known information, imiglucerase is a recombinant beta-glucocerebrosidase, an enzyme replacement therapy whose efficacy in Gaucher disease is established. Its link to Hurler syndrome is weak.

Hurler syndrome (MPS I) is caused by a deficiency of a different lysosomal enzyme, alpha-L-iduronidase, which breaks down glycosaminoglycans. Imiglucerase does not supply this missing enzyme and acts on a different substrate. The only shared element is the broad concept of lysosomal storage disease and enzyme replacement therapy.

The high TxGNN score (0.9952) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be read as a hypothesis-generating signal, not as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Review | La Revue de medecine interne | General review of enzyme replacement therapy in lysosomal storage diseases. It covers the development of alglucerase/imiglucerase for Gaucher disease and therapies for Fabry disease. It offers only indirect context and no data on imiglucerase in Hurler syndrome. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000157 | Cerezyme | imiglucerase | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-imiglucerase-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cerezyme (EMA product number EMEA/H/C/000157), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Cerezyme (imiglucerase) is indicated for use as long-term enzyme replacement therapy in patients with a confirmed diagnosis of non-neuronopathic (Type 1) or chronic neuronopathic (Type 3) Gaucher disease who exhibit clinically significant non-neurological manifestations of the disease.
> The non-neurological manifestations of Gaucher disease include one or more of the following conditions:
> • anaemia after exclusion of other causes, such as iron deficiency
> • thrombocytopenia
> • bone disease after exclusion of other causes such as Vitamin D deficiency
> • hepatomegaly or splenomegaly

Source: [Cerezyme — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cerezyme-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000157; product information updated 16/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-imiglucerase-1 -->

## Safety Considerations

- **Drug Interactions**: One interaction was identified, with **miglustat** (Moderate level, DDInter). Miglustat is a substrate reduction therapy used in Gaucher disease.

Please refer to the SmPC for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There is no clinical trial evidence, and the only supporting publication is a general review that does not test imiglucerase in Hurler syndrome. Imiglucerase does not replace the missing enzyme (alpha-L-iduronidase) in MPS I, so the high model score lacks a mechanistic basis. Hurler syndrome already has disease-specific enzyme replacement therapy.

<!-- review:begin eu-lic-20261106-imiglucerase-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Hurler syndrome already has disease-specific enzyme replacement therapy. In addition, the only EU authorization for imiglucerase is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-imiglucerase-1 -->

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence that glucocerebrosidase could affect glycosaminoglycan accumulation in MPS I
- Detailed mechanism of action data (MOA)
- Safety information from the SmPC (warnings and contraindications)
- Clarification of the current EU regulatory and supply status

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization for imiglucerase is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cerezyme added as a quotation | Added a sourced section | [Cerezyme — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cerezyme-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

