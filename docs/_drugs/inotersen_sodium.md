---
layout: default
title: Inotersen Sodium
parent: AI Predictions (L5)
nav_order: 341
evidence_level: L5
indication_count: 10
drugbank_id: DB14713
monitor_inn: "Inotersen"
predicted_indications: ["acute intermittent porphyria", "appendicitis", "IgG4-related pachymeningitis", "IgG4-related retroperitoneal fibrosis", "non-infectious meningitis", "peritonitis", "infectious meningitis", "IgG4-related mesenteritis", "IgG4-related mediastinitis", "eosinophilic angiocentric fibrosis"]
last_modified_at: 2026-12-22
description: "Inotersen Sodium: predicted new indication Acute intermittent porphyria (evidence level L5). Approved use: Treatment of stage 1 or Stage 2 polyneuropathy in adult patients with…"
---

# Inotersen Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Inotersen Sodium: Acute intermittent porphyria
{: .text-alpha }

## One-Sentence Summary

Inotersen sodium is an antisense oligonucleotide that lowers transthyretin (TTR) production and is marketed in the EU as Tegsedi.
The TxGNN model predicts it may be relevant to **acute intermittent porphyria**, but the data compiled for this report contain **no clinical trials** and only **1 publication**, a broad review that does not study this disease directly.
The prediction therefore rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of stage 1 or Stage 2 polyneuropathy in adult patients with hereditary transthyretin amyloidosis (hATTR). |
| Predicted New Indication | Acute intermittent porphyria |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of inotersen sodium as: Transthyretin mRNA antisense inhibitor ([ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537), CC BY-SA 3.0; accessed 2026-12-22.) Based on what is known, inotersen is a 2'-O-methoxyethyl antisense oligonucleotide that silences hepatic TTR mRNA, reducing circulating TTR protein.

Acute intermittent porphyria arises from a deficiency of hepatic porphobilinogen deaminase. Its targeted treatment is an siRNA (givosiran) directed at ALAS1, not TTR. No direct mechanistic link between TTR knockdown and this disease has been established.

The only retrieved publication is a broad review of genetic neuromuscular disorders and their therapies. It likely discusses both porphyria and hereditary TTR amyloidosis, so the association is probably indirect, reflecting a shared neuropathy and oligonucleotide-therapy context. The high TxGNN score most likely reflects proximity within the model's data rather than a biological rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30847674](https://pubmed.ncbi.nlm.nih.gov/30847674/) | 2019 | Review | Neurological Sciences | Broad review of genetic neuromuscular disorders and the new therapies for peripheral neuropathies, including treatments for hereditary transthyretin amyloidosis. It is not a study of acute intermittent porphyria. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004782 | Tegsedi | inotersen sodium | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

For context, the rationale compiled for other predictions notes that inotersen's known safety signals, thrombocytopenia and glomerulonephritis, would be a particular concern in acutely ill patients.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies inotersen in acute intermittent porphyria, and no mechanistic link is established. The high score appears to be a model-based association, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism-of-action data for inotersen from a source such as DrugBank
- Warnings and contraindications from the EMA product information
- A biological rationale, or preclinical data, connecting TTR lowering to porphyria pathophysiology
- Drug interaction data, which were not found

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

