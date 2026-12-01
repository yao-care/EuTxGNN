---
layout: default
title: Fenofibrate
parent: AI Predictions (L5)
nav_order: 256
evidence_level: L5
indication_count: 1
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-20
description: "Fenofibrate: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Mixed dyslipidaemia in high cardiovascular risk adults (to reduce tri…"
---

# Fenofibrate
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

## Fenofibrate: From Mixed Dyslipidaemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Fenofibrate is a lipid-lowering drug, which has been authorised in the European Union in fixed-dose combination products (current status: see the Quick Overview and the table under EU Market Information) for mixed dyslipidaemia in high cardiovascular risk adults.
The TxGNN model predicts it may be relevant to **cholesterol-ester transfer protein (CETP) deficiency**, but there are **0 registered clinical trials** and only **3 preclinical or mechanistic publications**, none of which studies the disease itself in patients.

<!-- review:begin eu-lic-20261201e-fenofibrate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "lipid-lowering drug, authorised in the European Union in fixed-dose combination products" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-fenofibrate-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Mixed dyslipidaemia in high cardiovascular risk adults (to reduce triglycerides and increase HDL-C when LDL-C is controlled on a statin) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fenofibrate: "The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce), label version 2025-10-01; accessed 2026-11-19.) Based on general pharmacology, fenofibrate is a PPAR-alpha agonist. This class raises HDL cholesterol and lowers triglycerides, partly by increasing apoA-I and apoA-II expression and lipoprotein lipase activity.

The link to CETP deficiency is indirect and pathway-based, running through HDL metabolism and lipid remodelling. Mouse studies show that fenofibrate enlarges HDL particles by inducing the phospholipid transfer protein (PLTP) gene. Another mouse study combined fenofibrate with CETP inhibition and observed increased HDL-C and reduced LDL-C.

The rationale is weak, however. CETP deficiency is already characterised by markedly elevated HDL-C, and fenofibrate would not correct the underlying genetic defect. The therapeutic benefit is therefore unclear. The high TxGNN score is a computational prediction and is not backed by clinical data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Preclinical (transgenic mice) | J Cardiovasc Pharmacol Ther | Combining CETP inhibition (torcetrapib) with PPAR-alpha agonism (fenofibrate) in human ApoB100/CETP transgenic mice increased HDL-C and reduced LDL-C |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Preclinical (mice) | J Biol Chem | Fenofibrate-induced HDL enlargement in mice is explained by induction of the PLTP gene |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Preclinical/mechanistic | Front Physiol | Plasma HDL-C did not correlate with fecal cholesterol excretion or cholesterol efflux capacity, suggesting HDL function matters more than HDL level |

None of these studies directly investigates fenofibrate in patients with CETP deficiency.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001243 | Pravafenix | fenofibrate; pravastatin | Valid |
| EMEA/H/C/002559 | Cholib | fenofibrate; simvastatin | Valid |

<!-- licenses:end -->

Both products are fixed-dose combinations of fenofibrate with a statin (simvastatin in Cholib, pravastatin in Pravafenix). Their approvals apply to those combinations and not to fenofibrate as a single ingredient.

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** The knowledge graph links fenofibrate with a number of conditions as contraindications. These include liver failure, liver disease, pancreatitis, gallbladder disease and gallstones (cholelithiasis), muscle disorders (myopathy, rhabdomyolysis), impaired renal function, and blood disorders (thrombocytopenia, anaemia, leukopenia, agranulocytosis, neutropenia and several congenital neutropenia syndromes).
- **Drug Interactions:** 100 interactions were found, and the 20 listed in the data compiled for this report are all of moderate severity. They include sulfonylureas (acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide), many insulin products, chenodeoxycholic acid and esomeprazole.

Please refer to the SmPC for authoritative warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or human study directly addresses fenofibrate in CETP deficiency, and the three publications are preclinical or mechanistic, so the evidence level is L5. The mechanistic rationale is also unclear, since the disease already features high HDL-C. The high TxGNN score alone does not justify proceeding.

**To proceed, the following is needed:**
- Mechanism of action data for fenofibrate
- Evidence on whether lowering triglycerides or modifying lipoproteins offers any clinical benefit in CETP deficiency
- Review of the SmPC warnings and contraindications, which were not available for this report
- Review of the safety signals above (hepatic, biliary, muscle, renal and haematological) if any study is planned

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-01 | "lipid-lowering drug, authorised in the European Union in fixed-dose combination products" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

