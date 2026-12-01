---
layout: default
title: Pseudoephedrine
parent: AI Predictions (L5)
nav_order: 503
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-12
description: "Pseudoephedrine: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Symptomatic treatment of seasonal allergic rhinitis when accompanied…"
monitor_inn: "pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
---

# Pseudoephedrine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Pseudoephedrine: From Seasonal Allergic Rhinitis with Nasal Congestion to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Pseudoephedrine is a decongestant, originally authorised in the EU (as the combination product Aerinaze) for the symptomatic treatment of seasonal allergic rhinitis accompanied by nasal congestion.
The TxGNN model predicts it may be useful for **nasal cavity disease**, but there are **no registered clinical trials** and only **7 publications**, most of them preclinical or reviews, so the support is limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Symptomatic treatment of seasonal allergic rhinitis when accompanied by nasal congestion |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pseudoephedrine as: Norepinephrine transporter releasing agent ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacology, pseudoephedrine is a sympathomimetic that stimulates alpha-adrenergic receptors in the nasal mucosa. This causes vasoconstriction and reduces mucosal swelling, which relieves nasal congestion.

The original indication (nasal congestion in seasonal allergic rhinitis) and the predicted indication (nasal cavity disease) overlap heavily. Congestion is a common symptom across many nasal conditions. The prediction is therefore better seen as an extension of the existing label than as a truly new use. The 0.9975 score is a computational prediction only and is not itself clinical evidence.

One other prediction was also generated. **Allergic urticaria** (score 0.9914) is supported only by papers on antihistamines, not pseudoephedrine, which does not block histamine H1 receptors. It is rated L5 and Hold.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Clinical pharmacology study | Am J Rhinol | Compared oral and topical decongestant effects of phenylpropanolamine and d-pseudoephedrine on nasal cavity dimensions using acoustic rhinometry |
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | Overview of nonallergic rhinitis, a group of disorders with nasal congestion, rhinorrhea and sneezing |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Preclinical (cat) | Am J Rhinol Allergy | Loratadine plus montelukast decongestion in a feline model; d-pseudoephedrine also tested with and without desloratadine |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Preclinical (dog) | Am J Rhinol | Dog model of allergic nasal congestion in ragweed-sensitised animals |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Preclinical (dog) | J Pharmacol Toxicol Methods | Pharmacological characterisation of a chronic dog model of nasal congestion |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Preclinical (dog) | Am J Rhinol | Acoustic rhinometry dog model for studying nasal congestion |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Preclinical animal study | J Pharmacol Exp Ther | Selective α2c-adrenergic agonists in nasal congestion models (not specific to pseudoephedrine) |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000772 | Aerinaze | desloratadine; pseudophedrine sulfate | Valid |

<!-- licenses:end -->

---

## Safety Considerations

- **Disease-related cautions from the knowledge graph** (not label text): the TxGNN knowledge graph links pseudoephedrine to contraindication edges for many conditions. Main groups:
  - Cardiovascular and cerebrovascular: hypertension, congestive heart failure, coronary artery disease, stroke and cerebrovascular disorders
  - Metabolic and endocrine: diabetes mellitus, diabetic ketoacidosis, hypothyroidism
  - Liver, kidney and gastrointestinal: liver disease and failure, kidney disease, peptic and gastric ulcer, pancreatitis, inflammatory bowel disease
  - Other: epilepsy, COPD, benign prostatic hyperplasia, substance abuse or dependence
- **Drug Interactions**: 150 interactions were identified. The sample reviewed included mostly moderate-level interactions with antidiabetic agents (e.g. acarbose, glimepiride, glipizide, glyburide, insulins, canagliflozin, dapagliflozin, empagliflozin, exenatide, dulaglutide), and with diethylpropion. Interaction with ascorbic acid is minor.

Please refer to the SmPC for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for nasal cavity disease is mechanistically plausible but largely duplicates the existing label. No clinical trials exist, and the literature is mainly preclinical or review material. Label-based safety information is unavailable. The other two predicted indications have no direct supporting evidence.

<!-- review:begin eu-lic-20261106-pseudoephedrine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The EU authorisation is cancelled, and label-based safety information is unavailable." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pseudoephedrine-1 -->

**To proceed, the following is needed:**
- The SmPC warnings and contraindications, to allow safety screening
- Mechanism of action data from DrugBank
- Clinical studies of pseudoephedrine in specific nasal cavity disorders (for example nonallergic rhinitis)
- A defined target condition and formulation
- A cardiovascular and metabolic safety review, given the many knowledge-graph contraindications and antidiabetic interactions

<!-- review:begin eu-lic-20261106-pseudoephedrine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A defined target condition and formulation, given the cancelled authorisation" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pseudoephedrine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorisation is cancelled, and l" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled authorisation" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

