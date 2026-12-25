---
layout: default
title: Oritavancin
parent: AI Predictions (L5)
nav_order: 450
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Oritavancin"
predicted_indications: ["Bacteroidaceae infectious disease", "ophthalmic herpes zoster", "Mycoplasma pneumoniae pneumonia"]
description: "Oritavancin: predicted new indication Bacteroidaceae infectious disease (evidence level L5). Approved use: Tenkasi is indicated for the treatment of acute bacterial skin and sk…"
---

# Oritavancin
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

## Oritavancin: Bacteroidaceae infectious disease
{: .text-alpha }

## One-Sentence Summary

Oritavancin is a lipoglycopeptide antibiotic, originally used to treat acute bacterial skin and skin structure infections (ABSSSI) in adults and children aged 3 months and older.
The TxGNN model predicts it may be effective for **Bacteroidaceae infectious disease**, but the data compiled for this report contain **no clinical trials and no publications** supporting this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Tenkasi is indicated for the treatment of acute bacterial skin and skin structure infections (ABSSSI) in adults and paediatric patients aged 3 months and older (see sections 4.2, 4.4 and 5.1). Consideration should be given to official guidance on the appropriate use of antibacterial agents. |
| Predicted New Indication | Bacteroidaceae infectious disease |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 (indirect plausibility only; no direct evidence) |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for oritavancin: "Oritavancin is an antibacterial drug. […] Oritavancin has three mechanisms of action: (i) inhibition of the transglycosylation (polymerization) step of cell wall biosynthesis by binding to the stem peptide of peptidoglycan precursors; (ii) inhibition of the transpeptidation (crosslinking) step of cell wall biosynthesis by binding to the peptide bridging segments of the cell wall; and (iii) disruption of bacterial membrane integrity, leading to depolarization, permeabilization, and cell death. These multiple mechanisms contribute to the concentration-dependent bactericidal activity of oritavancin." ([DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220), label version 2026-09-15; accessed 2026-11-19.) Oritavancin is a lipoglycopeptide that inhibits bacterial cell wall synthesis, and it is active mainly against Gram-positive organisms. This is the basis of its approved use in skin infections.

The link to the predicted indication is weak. Bacteroidaceae (for example *Bacteroides fragilis*) are Gram-negative anaerobes. Their outer membrane generally prevents glycopeptides from reaching their target. The high TxGNN score (0.9948) is a model output only. General in vitro susceptibility data for anaerobes could offer indirect support, but none were provided. The L4 grade reflects this indirect plausibility and should be read as an upper bound.

Other predictions in the top 10 are less plausible. Several are viral, fungal or immune-mediated conditions (ophthalmic herpes zoster, infectious mononucleosis, tinea corporis, postinfectious vasculitis), and *Mycoplasma* lacks a cell wall. Two are more tractable:
- Orbital tissue penetration is unknown.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003785 | Tenkasi | oritavancin (diphosphate) | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-oritavancin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tenkasi (previously Orbactiv) (EMA product number EMEA/H/C/003785), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Tenkasi is indicated for the treatment of acute bacterial skin and skin structure infections (ABSSSI) in adults and paediatric patients aged 3 months and older (see sections 4.2, 4.4 and 5.1).
> Consideration should be given to official guidance on the appropriate use of antibacterial agents.

Source: [Tenkasi (previously Orbactiv) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tenkasi-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003785; product information updated 10/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-oritavancin-1 -->

## Safety Considerations

- **Drug Interactions**: 38 interactions were identified (DDInter). The only one rated Major is **heparin**. Moderate interactions include **warfarin**, **ticagrelor**, **cobicistat**, **fostamatinib**, **ethinylestradiol**, **hydrocodone**, and several oncology agents (abemaciclib, acalabrutinib, alpelisib, brigatinib, cabozantinib, crizotinib). Bortezomib is rated Minor. Only 20 of the 38 interactions were supplied.

Package-insert warnings and contraindications were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature, and the mechanism is poorly matched. Oritavancin mainly acts on Gram-positive bacteria, while Bacteroidaceae are Gram-negative anaerobes.

<!-- review:begin eu-lic-20261106-oritavancin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Oritavancin mainly acts on Gram-positive bacteria, while Bacteroidaceae are Gram-negative anaerobes. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-oritavancin-1 -->

**To proceed, the following is needed:**
- In vitro susceptibility data for oritavancin against *Bacteroides* and other anaerobes
- Mechanism of action data and SmPC warnings and contraindications
- Tissue penetration data for any alternative site of infection
- Clarification of the current regulatory and supply status

<!-- review:begin eu-lic-20261106-oritavancin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the current regulatory and supply status, given the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-oritavancin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tenkasi (previously Orbactiv) added as a quotation | Added a sourced section | [Tenkasi (previously Orbactiv) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tenkasi-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

