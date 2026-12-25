---
layout: default
title: Febuxostat
parent: Medium Evidence (L3-L4)
nav_order: 254
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
description: "Febuxostat: predicted new indication hypouricemia, renal (evidence level L4). Approved use: Treatment of chronic hyperuricaemia where urate deposition has alread…"
monitor_inn: "Febuxostat"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
---

# Febuxostat
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **3** 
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

## Febuxostat: From Chronic Hyperuricaemia to hypouricemia, renal
{: .text-alpha }

## One-Sentence Summary

Febuxostat is a xanthine oxidase inhibitor originally used to treat chronic hyperuricaemia in patients with gout, and to prevent and treat hyperuricaemia in adults receiving chemotherapy for haematologic malignancies at risk of tumour lysis syndrome.
The TxGNN model predicts it may be effective for **renal hypouricaemia**, but only **1 clinical trial** (weakly relevant) and **2 publications** (reviews/case-level) are linked to this prediction.
The mechanistic rationale is weak and the prediction is more likely a TxGNN model (deep learning) artefact than a real therapeutic opportunity.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of chronic hyperuricaemia where urate deposition has already occurred (including a history of, or presence of, tophus and/or gouty arthritis) |
| Predicted New Indication | Hypouricaemia, renal |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L4 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for febuxostat: "ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations." ([DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd), label version 2025-12-24; accessed 2026-11-19.) Febuxostat is known to be a non-purine selective xanthine oxidase inhibitor that lowers serum urate, and its efficacy in chronic hyperuricaemia and gout is established.

Renal hypouricaemia is the opposite problem. Serum urate is already low because of defective renal urate reabsorption (for example, loss of function of URAT1 or GLUT9). A urate-lowering drug has no obvious therapeutic rationale here and could worsen the condition. The high TxGNN score (deep learning model) most likely reflects similarities the model learned between related diseases, not biological evidence, rather than a true therapeutic opportunity.

The only plausible link is indirect and speculative. A 2023 case report describes a 16-year-old football player with familial renal hypouricaemia and recurrent exercise-induced acute kidney injury, in whom a non-purine selective xanthine oxidoreductase inhibitor was explored as prophylaxis when hydration alone failed. This is a single-patient observation, not evidence of efficacy.

Other predictions in the list (HPRT partial deficiency and Lesch-Nyhan syndrome) are mechanistically more coherent, since they involve urate overproduction. They largely overlap with the existing hyperuricaemia indication, and none addresses the neurological features of those diseases.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Phase 4 | Unknown | 100 | Prospective controlled study of the effect of uric acid control on stone recurrence and renal function in patients with calculi and hyperuricaemia. This is likely a hyperuricaemia study matched on drug name and is not direct evidence for renal hypouricaemia (relevance grade C). |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | Case report (classified as Review) | Internal Medicine | A 16-year-old footballer with familial renal hypouricaemia (URAT1 compound heterozygous mutations) had recurrent exercise-induced acute kidney injury. Hydration did not prevent it, and a non-purine xanthine oxidoreductase inhibitor (febuxostat) was considered as prophylaxis. |
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Review | Clinical Rheumatology | Narrative review of hypouricaemia (serum urate < 2 mg/dL), covering causes and what practicing rheumatologists should know. It does not support urate-lowering therapy in this condition. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000777 | Adenuric | febuxostat | Valid |
| EMEA/H/C/004374 | Febuxostat Viatris | febuxostat | Valid |
| EMEA/H/C/004773 | Febuxostat Krka | febuxostat | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-febuxostat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three authorizations are valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-febuxostat-1 -->

---

<!-- review:begin eu-lsmpc-20261225-febuxostat-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Adenuric (EMA product number EMEA/H/C/000777), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of chronic hyperuricaemia in conditions where urate deposition has already occurred (including a history, or presence of, tophus and/or gouty arthritis).
> ADENURIC is indicated in adults.

Source: [Adenuric — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/adenuric-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000777; product information updated 26/02/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-febuxostat-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from the TxGNN knowledge graph, not label text): stroke disorder, cerebrovascular disorder, cerebral infarction, myocardial infarction, coronary thrombosis, and hemoglobinopathy.
- **Drug Interactions**: 22 interactions were identified in total. The **major** interactions are:
  - Mercaptopurine
  - Azathioprine
  - Leflunomide
  - Teriflunomide

  **Moderate** interactions include theophylline and related xanthines (dyphylline, aminophylline, oxtriphylline), methotrexate, tioguanine, clofarabine, asparaginase and pegaspargase, brentuximab vedotin, trabectedin, epirubicin, naltrexone, and interferon beta products.
- **Other considerations**: Reducing urate production in conditions with purine overproduction may raise xanthine/hypoxanthine excretion, with a risk of xanthine nephropathy or stones. Please refer to the SmPC for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Renal hypouricaemia is a state of already low urate, so lowering urate further has no clear therapeutic logic. The supporting evidence is one weakly relevant trial and two literature items, including a single-patient case report. The high TxGNN score (deep learning model) may reflect similarities the model learned between related diseases, not biological evidence, rather than real therapeutic potential. The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information.

<!-- review:begin eu-lic-20261201s-febuxostat-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed, and all 3 of 3 licences are currently valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-febuxostat-2 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data and the SmPC safety information (warnings and contraindications)
- Mechanistic and clinical justification for urate-lowering in renal hypouricaemia, ideally with controlled data on exercise-induced acute kidney injury prevention
- Confirmation of what NCT04398251 actually studied
- If a related direction is pursued, consider the mechanistically more coherent HPRT deficiency indications, with attention to xanthine stone risk and cardiovascular safety

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-01 | “All three authorizations are valid” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “all 3 of 3 licences valid” → pointer to Quick Overview and table | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Adenuric added as a quotation | Added a sourced section | [Adenuric — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/adenuric-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

