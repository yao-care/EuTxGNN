---
layout: default
title: Bempedoic Acid
parent: AI Predictions (L5)
nav_order: 88
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Bempedoic Acid: predicted new indication Hyperthyroidism (evidence level L5). Approved use: Primary hypercholesterolaemia (heterozygous familial and non-familial…"
monitor_inn: "Bempedoic acid"
predicted_indications: ["hyperthyroidism", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "malignant catarrh", "infectious bovine rhinotracheitis", "cytomegalovirus infection", "hyperthyroxinemia", "drug-induced osteoporosis", "multiple endocrine neoplasia", "pregnancy associated osteoporosis"]
---

# Bempedoic Acid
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

## Bempedoic acid: From Hypercholesterolaemia to Hyperthyroidism
{: .text-alpha }

## One-Sentence Summary

Bempedoic acid (authorised in the EU as Nilemdo; current status: see the Quick Overview and the table under EU Market Information) is a lipid-lowering drug for adults with primary hypercholesterolaemia, mixed dyslipidaemia, or established or high-risk atherosclerotic cardiovascular disease.
The TxGNN model predicts it may be effective for **hyperthyroidism**, but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

<!-- review:begin eu-lic-20261201e-bempedoic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "(marketed in the EU as Nilemdo)" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-bempedoic_acid-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Primary hypercholesterolaemia (heterozygous familial and non-familial) and mixed dyslipidaemia in adults, plus cardiovascular risk reduction by lowering LDL-C |
| Predicted New Indication | Hyperthyroidism |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bempedoic acid: "Bempedoic acid is an adenosine triphosphate-citrate lyase (ACL) inhibitor that lowers LDL-C by inhibition of cholesterol synthesis in the liver. ACL is an enzyme upstream of 3-hydroxy-3-methyl-glutaryl-coenzyme A (HMG-CoA) reductase in the cholesterol biosynthesis pathway." ([DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9), label version 2026-06-25; accessed 2026-11-19.) Bempedoic acid is a non-statin cholesterol-lowering agent. It is understood to inhibit ATP-citrate lyase, an enzyme upstream of HMG-CoA reductase in cholesterol synthesis. Its efficacy in lowering LDL-C is established, but a mechanistic link to excess thyroid hormone is not apparent.

The high score (0.9961) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Hyperthyroidism is an endocrine disorder of thyroid hormone excess and is unrelated to the original lipid indication. Nothing in the available data connects ATP-citrate lyase inhibition to thyroid hormone production or action. The prediction should therefore be read as a hypothesis from the model, not as a finding with biological support.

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
| EMEA/H/C/004958 | Nilemdo | bempedoic acid | Valid |
| EMEA/H/C/004959 | Nustendi | bempedoic acid; ezetimibe | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-bempedoic_acid-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Nilemdo (EMA product number EMEA/H/C/004958), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hypercholesterolaemia and mixed dyslipidaemia
> Nilemdo is indicated in adults with primary hypercholesterolaemia (heterozygous familial and non- familial) or mixed dyslipidaemia, as an adjunct to diet:
> • in combination with a statin or statin with other lipid-lowering therapies in patients unable to reach low-density lipoprotein cholesterol (LDL-C) goals with the maximum tolerated dose of a statin (see sections 4.2, 4.3, and 4.4) or,
> • alone or in combination with other lipid-lowering therapies in patients who are statin-intolerant, or for whom a statin is contraindicated.

Source: [Nilemdo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nilemdo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004958; product information updated 27/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-bempedoic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 23 interactions were recorded in the DDI query. The main ones are:
  - **Major**: corticosteroids (hydrocortisone, prednisone, prednisolone, methylprednisolone, dexamethasone, betamethasone, triamcinolone, budesonide, deflazacort, fludrocortisone), levofloxacin, and simvastatin.
  - **Moderate**: rosuvastatin, empagliflozin, glyburide, repaglinide, rifaximin, selexipag, fexofenadine, and revefenacin.

Please refer to the SmPC for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no literature, and no plausible mechanistic link between ATP-citrate lyase inhibition and hyperthyroidism.

<!-- review:begin eu-lic-20261106-bempedoic_acid-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests only on a model score, with no clinical trials, no literature, and no plausible mechanistic link between ATP-citrate lyase inhibition and hyperthyroidism. The EU authorization is also currently cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-bempedoic_acid-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence linking the drug's pharmacology to thyroid hormone excess, supported by preclinical or mechanism studies
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC for the safety screen
- A separate evaluation of the better-supported HoFH prediction, if a candidate with real-world evidence is preferred

<!-- review:begin eu-lic-20261106-bempedoic_acid-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Warnings and contraindications from the SmPC for the safety screen / Clarification of the regulatory status of the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-bempedoic_acid-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also currently cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the regulatory status of the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9) |
| 2026-12-01 | "(marketed in the EU as Nilemdo)" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Nilemdo added as a quotation | Added a sourced section | [Nilemdo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nilemdo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

