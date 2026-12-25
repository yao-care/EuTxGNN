---
layout: default
title: Dexrazoxane
parent: AI Predictions (L5)
nav_order: 189
drugbank_id: DB00380
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Dexrazoxane: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Treatment of anthracycline extravasation"
monitor_inn: "Dexrazoxane"
predicted_indications: ["sclerosing cholangitis", "bronchitis", "paratyphoid fever", "conjunctivitis", "epiglottitis", "peritonitis", "laryngitis", "urinary tract infection (disease)", "pyelonephritis", "cystitis"]
---

# Dexrazoxane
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

## Dexrazoxane: From Anthracycline Extravasation to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Dexrazoxane was originally authorized in the EU (as Savene) for the treatment of anthracycline extravasation.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but this is a model prediction only: **0 clinical trials** and **0 publications** were found for this indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of anthracycline extravasation |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexrazoxane: "The mechanism by which dexrazoxane exerts its cytoprotective activity is not fully understood. Dexrazoxane is a cyclic derivative of EDTA that penetrates cell membranes. Results of laboratory studies suggest that dexrazoxane is converted intracellularly to a ring-opened chelating agent that interferes with iron-mediated free radical generation thought to be responsible, in part, for anthracycline-induced cardiomyopathy." ([DailyMed: dexrazoxane prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7c01089-85f5-40aa-b679-f53a425b4d68), label version 2025-07-31; accessed 2026-11-19.) Based on known information, dexrazoxane is a cardioprotectant and iron chelator used alongside anthracycline chemotherapy, and its efficacy in anthracycline extravasation was the basis of its EU authorization.

A speculative link to sclerosing cholangitis is that iron chelation and topoisomerase II modulation might reduce oxidative injury and inflammation in the biliary epithelium. This idea is not supported by any evidence compiled for this report. The very high prediction score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it should be treated as a hypothesis only.

The other predicted indications (bronchitis, paratyphoid fever, conjunctivitis, epiglottitis, peritonitis, laryngitis, urinary tract infection, pyelonephritis, cystitis) are mostly infectious or inflammatory conditions with no known link to dexrazoxane's mechanism. The only one with a plausible, though indirect, mechanistic angle is cystitis, through ferroptosis research. That is preclinical and does not involve dexrazoxane directly.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for sclerosing cholangitis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000682 | Savene | dexrazoxane hydrochloride | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-dexrazoxane-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Savene (EMA product number EMEA/H/C/000682), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Savene is indicated in adults for the treatment of anthracycline extravasation.

Source: [Savene — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/savene-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000682; product information updated 06/09/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-dexrazoxane-1 -->

## Cytotoxicity

Dexrazoxane is a chemoprotectant used with anthracycline chemotherapy rather than a cytotoxic anticancer drug in its own right, so it is not classified as antineoplastic and a full cytotoxicity profile is not provided. Please refer to the SmPC warnings and precautions for haematological monitoring and handling guidance.

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text)**: impaired renal function disease; non-infectious meningitis.
- **Drug Interactions**: 19 interactions were identified.
  - **Major (11)**: live vaccines and live biological products, namely BCG (Tice strain), measles, mumps, rubella, rotavirus, smallpox (vaccinia), typhoid (live), yellow fever and varicella zoster vaccines, and talimogene laherparepvec.
  - **Moderate (8)**: doxorubicin (including liposomal), dimethyl fumarate, diroximel fumarate, monomethyl fumarate, adenovirus type 4 vaccine antigen, *Bifidobacterium longum infantis*, *Lactobacillus acidophilus*, and live oral cholera vaccine.

Please refer to the SmPC for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for sclerosing cholangitis rests on the model score alone, with no clinical trials or literature (Evidence Level L5). The mechanistic link is speculative.

<!-- review:begin eu-lic-20261106-dexrazoxane-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The sole EU authorization has been cancelled, and the mechanistic link is speculative." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-dexrazoxane-1 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data for dexrazoxane
- Preclinical evidence (for example, iron or oxidative injury models in biliary disease) supporting a role in sclerosing cholangitis
- Review of the SmPC warnings and contraindications to complete the safety screening
- Assessment of route compatibility and renal-function considerations for any new use
- If a research direction is pursued, cystitis (ferroptosis-related mechanisms) may merit a separate exploratory look, but it currently has only indirect preclinical support

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "he sole EU authorization has been cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dexrazoxane prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7c01089-85f5-40aa-b679-f53a425b4d68) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Savene added as a quotation | Added a sourced section | [Savene — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/savene-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

