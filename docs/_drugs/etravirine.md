---
layout: default
title: Etravirine
parent: AI Predictions (L5)
nav_order: 247
evidence_level: L5
indication_count: 8
monitor_inn: "Etravirine"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-12-25
description: "Etravirine: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV-1 infection in antiretroviral-treatment-experienced adults and pa…"
---

# Etravirine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Etravirine: From HIV-1 Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Etravirine is an antiretroviral medicine that has been authorized in the EU (current status: see the Quick Overview and the table under EU Market Information) for treating HIV-1 infection in treatment-experienced patients.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but the data compiled for this report contain **0 clinical trials** and only **1 indirect publication** (a preclinical study of nanoparticle-based antiretroviral combinations for HIV).

<!-- review:begin eu-lic-20261201e-etravirine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "authorized in the EU for treating" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-etravirine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV-1 infection in antiretroviral-treatment-experienced adults and paediatric patients from 6 years of age (in combination with a boosted protease inhibitor and other antiretrovirals) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Etravirine is a non-nucleoside reverse transcriptase inhibitor (NNRTI). This class assignment comes from general knowledge of the drug. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for etravirine: "Etravirine is an antiretroviral drug. […] Etravirine is an NNRTI of HIV-1. Etravirine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site. Etravirine does not inhibit the human DNA polymerases α, β, and γ." ([DailyMed: Intelence (etravirine) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a9cbc29-9f15-4b24-8d86-206b82887f3d), label version 2023-08-15; accessed 2026-11-19.) It is used against HIV-1 in treatment-experienced patients.

Simian immunodeficiency virus (SIV) is a lentivirus closely related to HIV, which explains why a network-based model would place the two diseases close together. However, SIV (like HIV-2) is generally intrinsically less susceptible to NNRTIs, so the mechanistic link is plausible but uncertain. SIV infection is also mainly relevant as a preclinical animal model rather than as a human indication.

The single retrieved publication studies nanoparticle-based antiretroviral combinations against HIV. It does not study SIV directly, so it is indirect evidence. No cited study directly addresses SIV infection, which caps the evidence level at L5 (model prediction only). The other seven predictions (feline acquired immunodeficiency syndrome, a neurodevelopmental disorder, several benign tumours and an obsolete lipid disorder term) have no trials or literature and no identified mechanistic link. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26529558](https://pubmed.ncbi.nlm.nih.gov/26529558/) | 2015 | Preclinical in vitro study | Molecular Pharmaceutics | Nanoparticle-based antiretroviral drug combinations studied for synergistic inhibition of cell-free and cell-to-cell HIV transmission; indirect evidence, does not address SIV |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000900 | Intelence | Etravirine | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-etravirine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Intelence (EMA product number EMEA/H/C/000900), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> INTELENCE, in combination with a boosted protease inhibitor and other antiretroviral medicinal products, is indicated for the treatment of human immunodeficiency virus type 1 (HIV-1) infection in antiretroviral treatment-experienced adult patients and in antiretroviral treatment-experienced paediatric patients from 2 years of age (see sections 4.4, 4.5 and 5.1).

Source: [Intelence — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/intelence-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000900; product information updated 13/08/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-etravirine-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: The knowledge graph records contraindication relations with chronic hepatitis C virus infection, hepatitis C virus infection, chronic hepatitis B virus infection, peripheral nervous system disease and peripheral neuropathy. These are not taken from the product label and should be checked against the SmPC.
- **Drug Interactions**: The interaction query returned 100 records; the 20 listed are mostly Moderate, with one Minor (ranitidine). Examples of moderate interactions include:
  - Acid-suppressing agents: omeprazole, rabeprazole, cimetidine
  - Corticosteroids: dexamethasone, betamethasone, hydrocortisone, triamcinolone
  - Antidiabetic agents: pioglitazone, saxagliptin, linagliptin, glimepiride, chlorpropamide
  - Others: clarithromycin, metronidazole, aprepitant, eliglustat, dronabinol, naloxegol, naldemedine

Please refer to the SmPC for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone. No trial or publication directly studies SIV infection, SIV is intrinsically less susceptible to NNRTIs, and SIV is mainly an animal-model disease rather than a human indication.

**To proceed, the following is needed:**
- Direct preclinical data on etravirine activity against SIV reverse transcriptase or in SIV infection models
- Mechanism-of-action data for etravirine
- Label warnings and contraindications from the SmPC for safety screening
- Clarification of whether a veterinary or animal-model use, rather than a human indication, is the intended goal

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not available in the compiled data, so this class assignment comes from general knowledge of the drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Intelence (etravirine) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a9cbc29-9f15-4b24-8d86-206b82887f3d) |
| 2026-12-01 | "authorized in the EU for treating" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Intelence added as a quotation | Added a sourced section | [Intelence — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/intelence-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

