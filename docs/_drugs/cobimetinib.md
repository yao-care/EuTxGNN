---
layout: default
title: Cobimetinib
parent: AI Predictions (L5)
nav_order: 156
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Cobimetinib: predicted new indication Amyotrophic lateral sclerosis (evidence level L5). Approved use: Use in combination with vemurafenib for adult patients with unresecta…"
monitor_inn: "cobimetinib"
predicted_indications: ["amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "Mills syndrome", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "amyotrohpic lateral sclerosis type 22", "monomelic amyotrophy"]
---

# Cobimetinib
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

## Cobimetinib: From BRAF V600-Mutant Melanoma to Amyotrophic Lateral Sclerosis
{: .text-alpha }

## One-Sentence Summary

Cobimetinib was originally used, in combination with vemurafenib, to treat unresectable or metastatic melanoma with a BRAF V600 mutation.
The TxGNN model predicts it may be effective for **amyotrophic lateral sclerosis (ALS)**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. The prediction rests on a computational score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Use in combination with vemurafenib for adult patients with unresectable or metastatic melanoma with a BRAF V600 mutation |
| Predicted New Indication | Amyotrophic lateral sclerosis |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cobimetinib: "Cobimetinib is a reversible inhibitor of mitogen-activated protein kinase (MAPK)/extracellular signal regulated kinase 1 (MEK1) and MEK2. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6), label version 2026-07-29; accessed 2026-11-19.) Based on known pharmacology, cobimetinib is a MEK1/2 inhibitor that blocks the MAPK/ERK signalling pathway. Its efficacy in BRAF V600-mutant melanoma, where it is combined with the BRAF inhibitor vemurafenib, has been established.

MAPK/ERK pathway activation has been implicated in neuroinflammation and motor neuron stress responses in ALS models. This offers a plausible but unvalidated rationale for the prediction. Melanoma and ALS are very different diseases, and no direct similarity between the original and new indication has been established.

Important caveats:
- The TxGNN score is very high (0.9973), but it is a computational prediction only.
- Brain penetration is a concern, because cobimetinib is thought to be a P-glycoprotein substrate. This has not been assessed here.
- Other top predictions are mostly rare motor neuron or genetic disorders (e.g., Mills syndrome, monomelic amyotrophy, ALS type 22). They share the same speculative rationale and are likely correlated with the ALS prediction. Several others (e.g., polymicrogyria, axial spondylometaphyseal dysplasia) have no supported mechanistic link.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003960 | Cotellic | cobimetinib hemifumarate | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-cobimetinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cotellic (EMA product number EMEA/H/C/003960), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Cotellic is indicated for use in combination with vemurafenib for the treatment of adult patients with unresectable or metastatic melanoma with a BRAF V600 mutation (see sections 4.4 and 5.1).

Source: [Cotellic — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cotellic-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003960; product information updated 24/06/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cobimetinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (MEK inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list 266 interacting drugs. Examples of major interactions include:
  - Aprepitant
  - Dexamethasone
  - Clarithromycin
  - Cobicistat
  - Samarium (153Sm) lexidronam

  Examples of moderate interactions include cimetidine, clotrimazole, miconazole, naltrexone, rolapitant, ticagrelor, quinine and ivacaftor.
- **Class-related concerns noted in the predictions**: MEK inhibitors carry known ocular toxicity (e.g., serous retinopathy). Other toxicities of concern include dermatologic, hepatic and cardiac effects. These matter especially for any proposed use in retinal or benign, self-limiting conditions.

Please refer to the SmPC for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The ALS prediction has a very high model score but no registered trials, no literature and only a speculative mechanistic link (L5).

<!-- review:begin eu-lic-20261031-cobimetinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The ALS prediction has a very high model score but no registered trials, no literature and only a speculative mechanistic link (L5). The only EU authorization has been cancelled, and brain penetration and the toxicity profile raise concerns for a chronic neurodegenerative indication." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-cobimetinib-1 -->

**To proceed, the following is needed:**
- Preclinical evidence that MEK inhibition is beneficial in ALS models
- Assessment of central nervous system penetration, including P-gp efflux
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC, to support safety screening
- A risk-benefit assessment for long-term use in ALS, considering ocular, dermatologic, hepatic and cardiac toxicity
- Clarification of the product's availability

<!-- review:begin eu-lic-20261106-cobimetinib-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and of the product's availability" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cobimetinib-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization has been cancelled, and brain penetration and the toxicity profile raise concerns for a chronic neurodegenerative " | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "of the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cotellic added as a quotation | Added a sourced section | [Cotellic — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cotellic-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

