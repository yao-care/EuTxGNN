---
layout: default
title: Evolocumab
parent: AI Predictions (L5)
nav_order: 250
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Evolocumab: predicted new indication Symptomatic form of hemophilia in female carriers (evidence level L5). Approved use: Hypercholesterolaemia and mixed dyslipidaemia"
monitor_inn: "Evolocumab"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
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

## Evolocumab: From Hypercholesterolaemia to symptomatic form of hemophilia in female carriers
{: .text-alpha }

## One-Sentence Summary

Evolocumab is a PCSK9-inhibiting monoclonal antibody, originally used to lower LDL cholesterol in hypercholesterolaemia and established atherosclerotic cardiovascular disease.
The TxGNN model predicts it may be effective for **symptomatic hemophilia in female carriers**, but **no clinical trials and no publications** currently support this direction.
The prediction rests on the model score alone and has no biological rationale.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypercholesterolaemia and mixed dyslipidaemia; homozygous familial hypercholesterolaemia; established atherosclerotic cardiovascular disease |
| Predicted New Indication | Symptomatic form of hemophilia in female carriers |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for evolocumab: "Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e), label version 2026-10-12; accessed 2026-11-19.) From the known pharmacology, evolocumab binds PCSK9 (proprotein convertase subtilisin/kexin type 9). This increases the availability of LDL receptors on liver cells and lowers circulating LDL-C. Its efficacy in hypercholesterolaemia and in reducing cardiovascular risk is established.

The predicted new indication does not appear to be a reasonable fit. Hemophilia in female carriers results from deficient factor VIII or IX activity, which is unrelated to PCSK9 or LDL metabolism. The high TxGNN score (0.9982) is a TxGNN model (deep learning) prediction only and is not backed by biological rationale, trials or publications.

Other top-ranked predictions show the same pattern. Most are bleeding or clotting disorders (factor XI deficiency, thrombocytopenic purpura, hemorrhagic disease of the newborn, inherited thrombophilia), and none has supporting evidence. Familial apolipoprotein C-II deficiency has only an indirect link through lipid metabolism, and evolocumab does not address its primary defect.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003766 | Repatha | Evolocumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-evolocumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Repatha (EMA product number EMEA/H/C/003766), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hypercholesterolaemia and mixed dyslipidaemia
> Repatha is indicated in adults with primary hypercholesterolaemia (heterozygous familial and non-familial) or mixed dyslipidaemia, and in paediatric patients aged 10 years and over with heterozygous familial hypercholesterolaemia, as an adjunct to diet:
> • in combination with a statin or statin with other lipid-lowering therapies in patients unable to reach LDL-C goals with the maximum tolerated dose of a statin or,
> • alone or in combination with other lipid-lowering therapies in patients who are statin-intolerant, or for whom a statin is contraindicated.

Source: [Repatha — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/repatha-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003766; product information updated 14/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-evolocumab-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

The only drug interaction record is a pharmacology entry linking evolocumab to its target, PCSK9. This is the intended mechanism, not a drug-drug interaction.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score (L5), with no clinical trials or literature. The pharmacology gives no plausible link between PCSK9 inhibition and the factor VIII/IX deficiency behind symptomatic hemophilia in female carriers.

<!-- review:begin eu-lic-20261106-evolocumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The pharmacology gives no plausible link between PCSK9 inhibition and the factor VIII/IX deficiency behind symptomatic hemophilia in female carriers. The EU authorization is also listed as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-evolocumab-1 -->

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank
- Safety information from the SmPC, including warnings and contraindications
- Confirmation of the current EU authorization status of Repatha
- A credible biological rationale and preclinical evidence before any clinical development
- Review of the other top-ranked predictions. Familial apolipoprotein C-II deficiency is the only one with even an indirect lipid-metabolism link, and it also has no supporting evidence.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also listed as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Repatha added as a quotation | Added a sourced section | [Repatha — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/repatha-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

