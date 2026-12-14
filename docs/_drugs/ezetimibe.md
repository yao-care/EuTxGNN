---
layout: default
title: Ezetimibe
parent: AI Predictions (L5)
nav_order: 252
evidence_level: L5
indication_count: 1
monitor_inn: "Ezetimibe"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-15
description: "Ezetimibe: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Primary hypercholesterolaemia (heterozygous familial and non-familial…"
---

# Ezetimibe
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Ezetimibe: From Hypercholesterolaemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Ezetimibe is a cholesterol absorption inhibitor, used to lower LDL cholesterol in primary hypercholesterolaemia, mixed dyslipidaemia and to reduce cardiovascular risk.
The TxGNN model predicts it may be relevant to **cholesterol-ester transfer protein (CETP) deficiency**.
This prediction currently has **no registered clinical trials** and **2 publications**, neither of which directly studies this disease, so it rests on model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Primary hypercholesterolaemia (heterozygous familial and non-familial) and mixed dyslipidaemia; reduction of cardiovascular risk by lowering LDL-C (per the Nustendi licence, an ezetimibe + bempedoic acid combination) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ezetimibe: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), label version 2026-10-08; accessed 2026-11-19.) From general pharmacology, ezetimibe inhibits NPC1L1-mediated intestinal cholesterol absorption, which lowers LDL-C.

CETP deficiency is a genetic condition in which less cholesteryl ester is transferred from HDL to apoB-containing lipoproteins. This raises HDL-C and tends to lower LDL-C. Both ezetimibe and CETP deficiency act on related lipid pathways, so the model links them.

However, the link is indirect and largely theoretical. CETP deficiency usually does not require LDL-lowering treatment, and a plausible therapeutic rationale for adding ezetimibe has not been established. The high score (0.9909) is a TxGNN model (deep learning) output only. It may reflect similarities the model learned between related diseases, not biological evidence, and it is not backed by clinical data in the compiled records.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Review | European Heart Journal | Overview of lipid-lowering targets (LDL-C, triglycerides, apoB, Lp(a)) and the enzymes and proteins they act on; general background, not specific to CETP deficiency |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Preclinical animal study | International Journal of Molecular Sciences | Heterozygous Ldlr-deficient hamster model (with functional CETP) used to evaluate a PCSK9 antibody; does not involve ezetimibe or CETP deficiency as a treatment target |

Neither publication directly studies ezetimibe in CETP deficiency.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004959 | Nustendi | bempedoic acid; ezetimibe | Valid |
| EMEA/H/C/006517 | Evlarco | ezetimibe; obicetrapib hemicalcium | Valid |

<!-- licenses:end -->

Note: Nustendi is a combination product (bempedoic acid + ezetimibe). Its licence should not be taken to describe how ezetimibe alone is authorised.

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: The knowledge graph lists contraindication relations with pancreatitis, liver disease, gallbladder disease, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, substance abuse/dependence, rhabdomyolysis and nodular fasciitis. These come from graph data, not from the product label, and should be verified against the SmPC.
- **Drug Interactions**: 100 interactions were found in total. Those rated Moderate include chenodeoxycholic acid, eluxadoline, rosuvastatin and simvastatin. Others (for example calcitriol, pantoprazole, glimepiride, metformin, omeprazole and morphine) have an unknown severity level.

Please also refer to the SmPC for label-based warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No clinical trial or publication directly studies ezetimibe in CETP deficiency (Evidence Level L5), and the therapeutic rationale is weak because CETP deficiency typically does not need LDL-lowering treatment.

**To proceed, the following is needed:**
- Clarification of a clinical rationale: whether any patients with CETP deficiency have a treatable lipid problem that ezetimibe would address
- Mechanism of action data for ezetimibe
- Label-based warnings and contraindications from the SmPC
- Mechanistic or observational studies directly in CETP deficiency before any clinical development

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

