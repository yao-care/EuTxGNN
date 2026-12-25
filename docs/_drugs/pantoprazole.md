---
layout: default
title: Pantoprazole
parent: AI Predictions (L5)
nav_order: 465
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Pantoprazole"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: predicted new indication Duodenal obstruction (evidence level L5). Approved use: Short-term treatment of reflux symptoms (e.g. heartburn…"
---

# Pantoprazole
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Pantoprazole is a proton pump inhibitor originally authorized in the EU for short-term treatment of reflux symptoms (heartburn, acid regurgitation) in adults.
This is effectively an on-label class use of the drug rather than true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Short-term treatment of reflux symptoms (e.g. heartburn, acid regurgitation) in adults. |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 5) |
| Number of Authorizations | 5 (valid: 3) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Pantoprazole irreversibly inhibits the gastric H+/K+ ATPase (the proton pump) in parietal cells. This suppresses acid secretion, which allows ulcers to heal. According to the Mechanism of Action section of the US FDA-approved prescribing information for pantoprazole: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), label version 2026-11-06; accessed 2026-11-19.) This mechanism is well described in the literature compiled for this report.

Reflux symptoms and peptic ulcer are both driven by excess gastric acid exposure. Reducing acid load is the common mechanism, so the prediction extends the drug's existing acid-related use rather than introducing a new biological concept.

Other top-ranked predictions such as duodenal ulcer and gastric ulcer follow the same logic and are also well supported. Predictions such as acne, duodenal obstruction and the mastocytosis entities have no plausible mechanistic link and look like model artifacts (see Conclusion).

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Phase 3 | Completed | 323 | Multicenter, randomized, double-blind, active-controlled trial of ilaprazole vs pantoprazole triple therapy (7 days) for H. pylori eradication in gastric/duodenal ulcer patients. The comparator and endpoint details should be verified. |

The related disease entities duodenal ulcer and gastric ulcer have additional pantoprazole trials (for example NCT00843063, a Phase 4 trial of famotidine vs pantoprazole in preventing recurrent aspirin-induced ulcer, n=161), which add indirect support.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systematic review / network meta-analysis | Am J Gastroenterol | P-CAB vs PPI for healing grade C/D esophagitis (indirect to ulcer) |
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | Multicenter RCT (tegoprazan, not pantoprazole) | Gut Liver | Tegoprazan for endoscopic resection-induced artificial ulcers (indirect) |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Review | Clin Drug Investig | Pantoprazole binds irreversibly to the proton pump; no drug interactions identified in numerous studies |
| [10450061](https://pubmed.ncbi.nlm.nih.gov/10450061/) | 1999 | Review | Pharmacology | Relative efficacy of PPIs; similar dose-response relationships at equal milligram doses |
| [16961157](https://pubmed.ncbi.nlm.nih.gov/16961157/) | 2006 | Review | Int J Clin Pharmacol Ther | Impact of CYP2C19 polymorphism on PPI action |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Comparative study | Am J Gastroenterol | Pantoprazole vs ranitidine in duodenal ulcer, Brazilian multicenter study |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Comparative study | Hepatogastroenterology | Lansoprazole vs pantoprazole in active duodenal ulcer and H. pylori eradication |
| [8930575](https://pubmed.ncbi.nlm.nih.gov/8930575/) | 1996 | Pharmacology review | Eur J Gastroenterol Hepatol | Pantoprazole is acid-activated in the parietal cell and has a predictable activity profile |
| [38652367](https://pubmed.ncbi.nlm.nih.gov/38652367/) | 2024 | Preclinical (rat) | Inflammopharmacology | Pantoprazole plus mesenchymal stem cells in experimental gastric ulcer |
| [11060758](https://pubmed.ncbi.nlm.nih.gov/11060758/) | 2000 | Review | Expert Opin Investig Drugs | Update on gastric and duodenal ulcer therapy (H. pylori and NSAIDs as main causes) |

Most retrieved publications are reviews or comparisons among PPIs. Direct randomized evidence for pantoprazole in ulcer healing is stronger under the duodenal ulcer entity (for example PMID 7569755 and 7614102, both RCTs from 1995).

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001013 | Pantozol Control | pantoprazole | Valid |
| EMEA/H/C/001097 | Controloc Control | pantoprazole | Valid |
| EMEA/H/C/001098 | Somac Control | pantoprazole | Valid |
| EMEA/H/C/001099 | Pantecta Control | pantoprazole | Withdrawn |
| EMEA/H/C/001100 | Pantoloc Control | pantoprazole | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-pantoprazole-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Controloc Control (EMA product number EMEA/H/C/001097), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> CONTROLOC Control is indicated for short-term treatment of reflux symptoms (e.g. heartburn, acid regurgitation) in adults.

Source: [Controloc Control — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/controloc-control-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001097; product information updated 25/05/2023; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pantoprazole-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease relationships in the TxGNN knowledge graph, not from label text): osteoporosis, postmenopausal osteoporosis, bone fracture, and pernicious anemia. These are consistent with known concerns about long-term acid suppression (reduced calcium and vitamin B12 absorption) and should be verified against the SmPC.
- **Drug interactions**: 100 interactions were identified in the DDInter database. Examples include:
  - **Major**: acalabrutinib, atazanavir
  - **Moderate**: atorvastatin, bosutinib, alpelisib, apalutamide, fenofibrate, hydrochlorothiazide, amphotericin B, amikacin, amphetamine, armodafinil, bumetanide
  - **Minor**: acetylsalicylic acid, axitinib, bortezomib, brivaracetam, cyanocobalamin

Label-based warnings and contraindications were not available; please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Active peptic ulcer disease is a core acid-related indication. A completed Phase 3 randomized trial and a substantial body of ulcer-related literature (including randomized duodenal ulcer trials) support it, so the evidence level is L1. The guardrails reflect that the Phase 3 trial is a comparison of PPI-based H. pylori triple therapy rather than a pantoprazole-versus-placebo ulcer-healing study, and that safety label data are missing.

<!-- review:begin eu-lic-20261106-pantoprazole-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The guardrails reflect that all three EU centrally authorized products are cancelled, that the Phase 3 trial is a comparison of PPI-based H. pylori triple therapy rather than a pantoprazole-versus-placebo ulcer-healing study, and that safety label data are missing." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pantoprazole-2 -->

Other predictions in the ranking vary widely:
- **Duodenal ulcer and gastric ulcer**: L1, Proceed with Guardrails.
- **Peptic ulcer perforation and duodenogastric reflux**: L3, Research Question (adjunct or physiological evidence only).
- **Gastrojejunal ulcer**: L4, Research Question.
- **Duodenal obstruction, acne, and the two mastocytosis entities**: L5, Hold (no credible mechanistic link or no evidence; likely model artifacts).

**To proceed, the following is needed:**
- Warnings and contraindications from the current SmPC, since this information was not available for this report
- Confirmation of the comparator and endpoints of NCT02084420
- Clarification of the regulatory route
- Review of long-term safety concerns (bone health, vitamin B12 status) and the major drug interactions listed above
- Detailed mechanism of action data from DrugBank to complete the mechanistic analysis

<!-- review:begin eu-lic-20261106-pantoprazole-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the regulatory route, since the EU centrally authorized licences are all cancelled (national authorizations should be checked)" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pantoprazole-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "since the EU centrally authorized licences are all cancelled (national authorizations should be checked)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "that all three EU centrally authorized products are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data was not available in the structured drug record, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Controloc Control added as a quotation | Added a sourced section | [Controloc Control — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/controloc-control-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

