---
layout: default
title: Pioglitazone
parent: AI Predictions (L5)
nav_order: 487
drugbank_id: DB01132
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pioglitazone: predicted new indication Opsismodysplasia (evidence level L5). Approved use: Type 2 diabetes mellitus (monotherapy, dual or triple oral therapy…"
monitor_inn: "Pioglitazone"
predicted_indications: ["opsismodysplasia", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Pioglitazone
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

## Pioglitazone: From Type 2 Diabetes Mellitus to Opsismodysplasia
{: .text-alpha }

## One-Sentence Summary

Pioglitazone is an oral insulin-sensitising drug originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **opsismodysplasia**, a rare skeletal dysplasia,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (monotherapy, dual or triple oral therapy, and combination with insulin) |
| Predicted New Indication | Opsismodysplasia |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 6 of 14) |
| Number of Authorizations | 14 (valid: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pioglitazone: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), label version 2025-03-28; accessed 2026-11-19.) Pioglitazone is known as a thiazolidinedione that activates PPAR-gamma and improves insulin sensitivity. Its efficacy in type 2 diabetes is established, but any link to opsismodysplasia is speculative.

Opsismodysplasia is a rare skeletal dysplasia associated with INPPL1, a gene involved in PI3K/insulin signalling. The only plausible bridge to pioglitazone is this shared insulin-signalling biology. There is no clinical or literature evidence to support benefit. The high score (0.9959) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the list share the same limitation:

| Rank | Predicted Disease | Score | Evidence Level | Note |
|------|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9950 | L5 | Hypothetical immunomodulatory or diabetes-related link |
| 3 | Focal stiff limb syndrome | 0.9950 | L5 | Likely derived from similarity to the classic form |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9948 | L5 | Probably a diabetes-overlap association |
| 5–8 | Localised lipodystrophies (drug-induced, centrifugal, pressure-induced, idiopathic) | 99.18–0.9930 | L5 | Theoretical PPAR-gamma adipogenesis rationale only |
| 9 | Pancreatic agenesis | 0.9918 | L5 | Only indirect literature on type 2 diabetes |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for opsismodysplasia.

For reference, seven publications were retrieved for the rank-9 prediction (pancreatic agenesis). They are reviews and a comparator trial on thiazolidinediones or PPAR-gamma agonism in type 2 diabetes, and none address pancreatic agenesis directly:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20859539](https://pubmed.ncbi.nlm.nih.gov/20859539/) | 2010 | Review | Vasc Health Risk Manag | Pioglitazone plus alogliptin as a pathophysiologically sound combination in type 2 diabetes |
| [23680744](https://pubmed.ncbi.nlm.nih.gov/23680744/) | 2013 | Review | Hosp Pract (1995) | Pleiotropic effects of thiazolidinediones, including protection of beta-cell function |
| [15892654](https://pubmed.ncbi.nlm.nih.gov/15892654/) | 2005 | Review | Curr Mol Med | Clinical significance of PPAR-gamma agonism and potential beta-cell benefit |
| [22068250](https://pubmed.ncbi.nlm.nih.gov/22068250/) | 2012 | Review | Endocr Pract | Targeting insulin resistance and beta-cell dysfunction in prediabetes |
| [16644631](https://pubmed.ncbi.nlm.nih.gov/16644631/) | 2006 | Clinical trial | Diabetes Care | Muraglitazar (a different dual PPAR agonist) versus pioglitazone in type 2 diabetes |
| [12149047](https://pubmed.ncbi.nlm.nih.gov/12149047/) | 2002 | Review | Drugs | Rosiglitazone (a different thiazolidinedione) in type 2 diabetes |
| [15832493](https://pubmed.ncbi.nlm.nih.gov/15832493/) | 2002 | Review | Treat Endocrinol | Rosiglitazone profile in type 2 diabetes |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000285 | Actos | pioglitazone hydrochloride | Valid |
| EMEA/H/C/002277 | Pioglitazone Accord | pioglitazone hydrochloride | Valid |
| EMEA/H/C/002324 | Pioglitazone Actavis | pioglitazone hydrochloride | Valid |
| EMEA/H/C/000655 | Competact | pioglitazone; metformin hydrochloride | Valid |
| EMEA/H/C/000680 | Tandemact | pioglitazone; glimepiride | Valid |
| EMEA/H/C/002178 | Incresync | alogliptin; pioglitazone | Valid |
| EMEA/H/C/000286 | Glustin | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/002021 | Sepioglin | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/002297 | Pioglitazone Teva | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/002309 | Paglitaz | pioglitazone hydrochloride | Lapsed |
| EMEA/H/C/002410 | Pioglitazone Teva Pharma | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/002453 | Pioglitazone Krka | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/002558 | Glidipion | pioglitazone hydrochloride | Withdrawn |
| EMEA/H/C/000893 | Glubrava | metformin hydrochloride; pioglitazone hydrochloride | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-pioglitazone-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Actos (EMA product number EMEA/H/C/000285), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Pioglitazone is indicated as second or third line treatment of type 2 diabetes mellitus as described below:

Source: [Actos — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/actos-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000285; product information updated 28/08/2023; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pioglitazone-1 -->

## Safety Considerations

- **Disease contraindications flagged in the knowledge graph** (not taken from label text): kidney disease, liver disease, gallbladder disease, congestive heart failure, and a broad group of pituitary and gonadal hormone deficiencies (e.g. hypopituitarism, hypogonadotropic hypogonadism, Kallmann syndrome, Sheehan syndrome), as well as adrenocortical insufficiency/Addison disease, thymus gland disease and infectious disease.
- **Drug Interactions**: 100 interactions were found in the interaction database. Most of those shown are Moderate, for example with abiraterone, acetazolamide, alpelisib, epinephrine, ethanol, formoterol, hydrochlorothiazide, hydrocortisone, phenylephrine, pseudoephedrine and salbutamol. A few are Minor, such as nifedipine, ethinylestradiol and topical corticosteroids.

Label-level warnings and contraindications were not available. Please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for opsismodysplasia is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications, and the mechanistic link is speculative. 

<!-- review:begin eu-lic-20261106-pioglitazone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Pioglitazone is marketed in this country, with 3 of 3 licences valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pioglitazone-1 -->

**To proceed, the following is needed:**
- Mechanism of action data to assess whether PPAR-gamma activity could plausibly affect INPPL1/PI3K-related bone biology
- Preclinical or case-level evidence in opsismodysplasia (cell or animal models)
- Label-level warnings and contraindications from the SmPC, which are required before any safety screening
- Clarification of current regulatory and supply status
- Re-evaluation of the lower-ranked predictions only if direct evidence emerges, since none currently have supporting trials

<!-- review:begin eu-lic-20261106-pioglitazone-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Clarification of current regulatory and supply status, given that the drug is marketed with 3 valid licences of 3" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pioglitazone-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "with 3 of 3 licences valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with 3 valid licences of 3" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Actos added as a quotation | Added a sourced section | [Actos — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/actos-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

