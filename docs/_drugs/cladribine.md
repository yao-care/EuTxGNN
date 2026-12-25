---
layout: default
title: Cladribine
parent: AI Predictions (L5)
nav_order: 151
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Cladribine: predicted new indication Parameningeal embryonal rhabdomyosarcoma (evidence level L5). Approved use: Treatment of adult patients with highly active relapsing multiple scl…"
monitor_inn: "Cladribine"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "liver sarcoma"]
---

# Cladribine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Cladribine: From Multiple Sclerosis and Hairy-Cell Leukaemia to Parameningeal Embryonal Rhabdomyosarcoma
{: .text-alpha }

## One-Sentence Summary

Cladribine is a purine nucleoside analogue originally used to treat highly active relapsing multiple sclerosis and hairy-cell leukaemia.
The TxGNN model predicts it may be effective for **parameningeal embryonal rhabdomyosarcoma**,
but **no clinical trials and no publications** currently support this prediction. It rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of adult patients with highly active relapsing multiple sclerosis (MS) as defined by clinical or imaging features |
| Predicted New Indication | Parameningeal embryonal rhabdomyosarcoma |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cladribine: "The mechanism by which cladribine exerts its therapeutic effects in patients with multiple sclerosis has not been fully elucidated but is thought to involve cytotoxic effects on B and T lymphocytes through impairment of DNA synthesis, resulting in depletion of lymphocytes." ([DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144), label version 2026-05-27; accessed 2026-11-19.) Based on general pharmacology, cladribine (2-chlorodeoxyadenosine) is resistant to adenosine deaminase and is phosphorylated by deoxycytidine kinase. It accumulates as cladribine triphosphate, which causes DNA strand breaks and apoptosis. Its effect is mainly in lymphocytes and monocytes, which have a high ratio of deoxycytidine kinase to 5'-nucleotidase.

Its proven activity is in lymphoid disease (hairy-cell leukaemia and multiple sclerosis). Rhabdomyosarcoma is a solid mesenchymal tumour and lacks this lymphocyte-specific enzyme profile. Activity there would be plausible only as a general cytotoxic effect.

The high score (0.9977) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same cluster produced several related predictions (embryonal rhabdomyosarcoma of the vagina, prostate and bile duct, and rhabdomyosarcoma in general). None of them has clinical or literature support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the lead prediction.

Among the lower-ranked predictions, the only publication found is PMID [15241520](https://pubmed.ncbi.nlm.nih.gov/15241520/) (2004, case report, *Der Hautarzt*). It describes successful cladribine therapy in smoldering systemic mastocytosis, linked to the "liver sarcoma" prediction. This is a haematologic neoplasm, so it does not support efficacy in rhabdomyosarcoma or liver sarcoma.

<!-- review:begin eu-lic-20261106-cladribine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Both authorizations are listed as cancelled in the data compiled for this report." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cladribine-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000504 | Litak | cladribine | Valid |
| EMEA/H/C/004230 | Mavenclad | cladribine | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-cladribine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Litak (EMA product number EMEA/H/C/000504), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> LITAK is indicated for the treatment of hairy cell leukaemia.

Source: [Litak — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/litak-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000504; product information updated 03/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cladribine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside analogue / antimetabolite) |
| Myelosuppression Risk | High. Knowledge-graph contraindication links include neutropenia, thrombocytopenia, agranulocytosis and anaemia |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function (kidney disease appears among the knowledge-graph contraindications), and neurological status (peripheral neuropathy appears among them) |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindications (knowledge-graph links, not label text)**: kidney disease, pyoureter, thrombocytopenia, neutropenia, agranulocytosis, anaemia, macrocytic anaemia, peripheral neuropathy, peripheral nervous system disease, hyperuricaemia.
- **Drug Interactions** (100 interactions recorded; main ones shown):
  - **Major**: systemic and other corticosteroids (hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, triamcinolone, budesonide); deferiprone; radiopharmaceuticals and radioimmunotherapy agents (ibritumomab tiuxetan, iobenguane I-131, tositumomab, samarium-153 lexidronam, strontium-89 chloride).
  - **Moderate**: palifermin, dipyridamole, cilostazol, eltrombopag.

Label-based warnings and contraindications were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a TxGNN model (deep learning) score. There are no clinical trials or publications for rhabdomyosarcoma, and the pharmacology of cladribine (selective for lymphoid cells) does not clearly fit this tumour type. The safety profile includes significant myelosuppression risk.

<!-- review:begin eu-lic-20261106-cladribine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Both EU authorizations are cancelled, and the safety profile includes significant myelosuppression risk." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cladribine-2 -->

**To proceed, the following is needed:**
- Preclinical data on cladribine in rhabdomyosarcoma cell lines or models, including dCK and 5'-nucleotidase expression
- Mechanism of action data (MOA)
- Label-based warnings and contraindications from the SmPC
- Clarification of the current EU regulatory status
- Comparison against established rhabdomyosarcoma chemotherapy regimens
- A myelosuppression and immunosuppression risk assessment for a paediatric and young adult population

<!-- review:begin eu-lic-20261106-cladribine-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the current EU regulatory status, since both authorizations are cancelled" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cladribine-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Both authorizations are listed as cancelled in the data compiled for this report" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Both EU authorizations are cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "since both authorizations are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data for the original indication is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Litak added as a quotation | Added a sourced section | [Litak — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/litak-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

