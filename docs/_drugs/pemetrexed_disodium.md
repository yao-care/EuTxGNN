---
layout: default
title: Pemetrexed Disodium
parent: AI Predictions (L5)
nav_order: 506
evidence_level: L5
indication_count: 3
drugbank_id: DB00642
monitor_inn: "Pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
last_modified_at: 2026-12-22
description: "Pemetrexed Disodium: predicted new indication Pleural adenomatoid tumor (evidence level L5). Approved use: Malignant pleural mesothelioma Alimta in combination with cisplatin i…"
---

# Pemetrexed Disodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Pemetrexed Disodium: Pleural adenomatoid tumor
{: .text-alpha }

Note: the main prediction is the first entry in the predicted list, "pleural adenomatoid tumor". The H1 and summary below follow that rule.

I need to correct that before proceeding. The first entry is "pleural adenomatoid tumor", so the title must use it.

## Pemetrexed disodium: multi-targeted antifolate → Pleural adenomatoid tumor
{: .text-alpha }

## One-Sentence Summary

Pemetrexed disodium is a multi-targeted antifolate chemotherapy that is marketed in the European Union for malignant pleural mesothelioma and non-small-cell lung cancer.
The TxGNN model predicts it may be effective for **pleural adenomatoid tumor**, but **no clinical trials and no publications** were compiled for this disease, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Malignant pleural mesothelioma Alimta in combination with cisplatin is indicated for the treatment of chemotherapy-naïve patients with unresectable malignant pleural mesothelioma. Non-small-cell lung cancer Alimta in combination with cisplatin is indicated for the first-line treatment of patients wi |
| Predicted New Indication | Pleural adenomatoid tumor |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 5 of 12) |
| Number of Authorizations | 12 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pemetrexed disodium: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), label version 2026-06-18; accessed 2026-12-22.) Based on known pharmacology, pemetrexed is a multi-targeted antifolate that inhibits thymidylate synthase, dihydrofolate reductase (DHFR) and glycinamide ribonucleotide formyltransferase (GARFT). This disrupts nucleotide synthesis and acts on rapidly proliferating malignant cells.

An adenomatoid tumor, however, is a benign mesothelial neoplasm that is usually treated by surgical removal. There is no clear reason to give a cytotoxic antifolate for a benign lesion, so the prediction is best seen as a model artifact until shown otherwise.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000564 | Alimta | pemetrexed | Valid |
| EMEA/H/C/003895 | Pemetrexed Fresenius Kabi | pemetrexed | Valid |
| EMEA/H/C/004072 | Pemetrexed Accord | pemetrexed disodium hemipentahydrate | Valid |
| EMEA/H/C/004109 | Armisarte | pemetrexed diacid monohydrate | Valid |
| EMEA/H/C/003970 | Pemetrexed Pfizer | pemetrexed disodium; pemetrexed disodium hemipentahydrate | Valid |
| EMEA/H/C/003788 | Ciambra | pemetrexed disodium hemipentahydrate | Withdrawn |
| EMEA/H/C/003905 | Pemetrexed medac | pemetrexed | Withdrawn |
| EMEA/H/C/003958 | Pemetrexed Krka | pemetrexed disodium | Withdrawn |
| EMEA/H/C/004011 | Pemetrexed Sandoz | pemetrexed disodium hemipentahydrate | Withdrawn |
| EMEA/H/C/004114 | Pemetrexed Lilly | pemetrexed | Withdrawn |
| EMEA/H/C/004488 | Pemetrexed Pfizer | pemetrexed ditromethamine | Withdrawn |
| EMEA/H/C/005848 | Pemetrexed Baxter | pemetrexed disodium heptahydrate | Withdrawn |

<!-- licenses:end -->

## Safety Considerations

No label-based warnings, contraindications or interaction data were available in the data compiled for this report. Please refer to the SmPC for safety information. Pemetrexed is a cytotoxic drug, so the risk-benefit balance for a benign condition is unfavorable.

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antifolate) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Complete blood count, liver and renal function (see SmPC) |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trials or publications address pleural adenomatoid tumor, and this benign tumor is normally managed surgically. The high score alone does not justify exposing patients to a cytotoxic drug.

**To proceed, the following is needed:**
- Any clinical or preclinical study that directly examines pemetrexed in adenomatoid tumor
- Mechanism-of-action data and label safety information (warnings, contraindications, interactions)
- A clinical argument that drug therapy would add benefit over surgical excision

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

