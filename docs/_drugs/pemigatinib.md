---
layout: default
title: Pemigatinib
parent: AI Predictions (L5)
nav_order: 479
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pemigatinib: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Locally advanced or metastatic cholangiocarcinoma with an FGFR2 fusio…"
monitor_inn: "Pemigatinib"
predicted_indications: ["multiple endocrine neoplasia", "amenorrhea (disease)", "HER2 positive breast carcinoma", "cytomegalovirus infection", "infectious bovine rhinotracheitis", "malignant catarrh", "amyotrophic lateral sclerosis", "amyotrohpic lateral sclerosis type 22", "axial spondylometaphyseal dysplasia"]
---

# Pemigatinib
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

## Pemigatinib: From Cholangiocarcinoma to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

Pemigatinib is a targeted cancer drug, originally used to treat adults with locally advanced or metastatic cholangiocarcinoma that carries an FGFR2 fusion or rearrangement.
The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but this is a model prediction only, with **0 clinical trials** and **0 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Locally advanced or metastatic cholangiocarcinoma with an FGFR2 fusion or rearrangement, after at least one prior line of systemic therapy |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pemigatinib: "Pemigatinib is a small molecule kinase inhibitor that targets FGFR1, 2 and 3 with IC 50 values of less than 2 nM. Pemigatinib also inhibited FGFR4 in vitro at a concentration approximately 100 times higher than those that inhibit FGFR1, 2, and 3." ([DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4), label version 2026-06-09; accessed 2026-11-19.) Pemigatinib is generally known as a selective inhibitor of FGFR1-3, and its efficacy in FGFR2-driven cholangiocarcinoma is the basis of its original approval.

FGFR signaling has been implicated in some endocrine tumours, so a hypothetical link exists. However, multiple endocrine neoplasia syndromes are typically driven by alterations in MEN1, RET, or CDKN1B, and the data compiled for this report do not establish a mechanistic connection to FGFR inhibition. The high score therefore comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are even less plausible. Amenorrhea, cytomegalovirus infection, and two veterinary diseases (infectious bovine rhinotracheitis and malignant catarrhal fever) have no clear FGFR-related rationale. Several amyotrophic lateral sclerosis entries overlap with one another. HER2-positive breast carcinoma has only a general review of kinase inhibitors (PMID 33513356) behind it, with no pemigatinib-specific evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top-ranked prediction (multiple endocrine neoplasia).

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005266 | Pemazyre | pemigatinib | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-pemigatinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Pemazyre (EMA product number EMEA/H/C/005266), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Pemazyre monotherapy is indicated for the treatment of adults with locally advanced or metastatic cholangiocarcinoma with a fibroblast growth factor receptor 2 (FGFR2) fusion or rearrangement that have progressed after at least one prior line of systemic therapy.

Source: [Pemazyre — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pemazyre-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005266; product information updated 26/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pemigatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor, FGFR1-3) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 50 interacting drugs in total. Of the 20 shown in the data compiled for this report, the major-level interactions are:
  - Aprepitant
  - Dexamethasone
  - Clarithromycin
  - Cobicistat
  - Lumacaftor
  - Chloramphenicol
  - Erythromycin
  - Ketoconazole
  - Fluconazole

  Moderate-level interactions include cimetidine, metreleptin, clotrimazole, glycerol phenylbutyrate, troglitazone, deferasirox, ivacaftor, zafirlukast, griseofulvin, elagolix, and osilodrostat. Many of these are CYP3A-related, so combination use needs careful review.
- **Class-related concern**: FGFR inhibitors are known to cause hyperphosphatemia and other endocrine and metabolic effects. This is a general class consideration and is not drawn from the product label.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone (L5).

<!-- review:begin eu-lic-20261031-pemigatinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on the model score alone (L5). There are no clinical trials or literature, no verified mechanistic link to multiple endocrine neoplasia, and the only EU authorization is cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-pemigatinib-1 -->

**To proceed, the following is needed:**
- Mechanism of action data to test whether FGFR inhibition is relevant to MEN1, RET, or CDKN1B-driven disease
- Preclinical or early clinical studies in multiple endocrine neoplasia
- Warnings and contraindications from the SmPC, which are currently missing and block safety screening
- A review of the interaction profile (especially strong CYP3A inhibitors) for the target population

<!-- review:begin eu-lic-20261106-pemigatinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A review of the interaction profile (especially strong CYP3A inhibitors) for the target population / Clarification of the cancelled EU authorization status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pemigatinib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "There are no clinical trials or literature, no verified mechanistic link to multiple endocrine neoplasia, and the only EU authorization is c" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the cancelled EU authorization status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Pemazyre added as a quotation | Added a sourced section | [Pemazyre — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pemazyre-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

