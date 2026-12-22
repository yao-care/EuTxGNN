---
layout: default
title: Amikacin Sulfate
parent: AI Predictions (L5)
nav_order: 45
evidence_level: L5
indication_count: 10
drugbank_id: DB00479
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "meningococcemia"]
last_modified_at: 2026-12-22
description: "Amikacin Sulfate: predicted new indication Paratyphoid fever (evidence level L5). Approved use: Arikayce liposomal is indicated for the treatment of non-tuberculous…"
---

# Amikacin Sulfate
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

## Amikacin Sulfate: Paratyphoid fever
{: .text-alpha }

## One-Sentence Summary

Amikacin sulfate is an aminoglycoside antibiotic with established activity against multidrug-resistant Gram-negative organisms and mycobacteria.
The current Evidence Pack contains **no TxGNN-predicted indications**, and regulatory, safety, and mechanism data are all unavailable.
A repurposing evaluation cannot be completed until the data gaps identified below are resolved.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Arikayce liposomal is indicated for the treatment of non-tuberculous mycobacterial (NTM) lung infections caused by Mycobacterium avium Complex (MAC) in adults with limited treatment options who do not have cystic fibrosis. |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Predicted New Indication | Paratyphoid fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 — no predictions or supporting studies available |
| Market Status (Taiwan) | Not marketed |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

No TxGNN-predicted indications are present in this Evidence Pack, so a mechanism-based repurposing rationale cannot be constructed. This section will be completed once a target indication is identified.

For reference: amikacin sulfate is a semi-synthetic aminoglycoside that inhibits bacterial protein synthesis by irreversibly binding the 30S ribosomal subunit, causing mRNA misreading and bactericidal activity. It retains coverage against many organisms resistant to other aminoglycosides due to its unique side-chain that prevents enzymatic inactivation. This mechanism is antibacterial in nature and would require careful examination of any non-infectious predicted indication to establish plausibility.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005264 | Arikayce liposomal | amikacin sulfate | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack is missing all three elements required to begin a repurposing evaluation — predicted indications, mechanism of action, and regulatory safety data — making it impossible to assess candidate viability at this stage.

**To proceed, the following is needed:**

- **Run TxGNN prediction pipeline** for amikacin sulfate to generate candidate disease indications; without at least one prediction, no evaluation workflow can begin
- **Parse the DrugBank result** — the query log confirms a successful hit (2026-03-26, result\_count: 1), but the DrugBank ID was not recorded and MOA data was not extracted; this should be resolved immediately as it is a High-severity gap
- **Retrieve the regulatory label** (SmPC or equivalent package insert) to populate safety warnings, contraindications, and dosing context; this is currently a Blocking gap
- **Confirm market authorization scope** — verify whether amikacin sulfate holds approvals in any jurisdiction relevant to the repurposing target (EU, US, Japan, etc.)
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

