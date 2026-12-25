---
layout: default
title: Dalbavancin
parent: AI Predictions (L5)
nav_order: 166
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Dalbavancin: predicted new indication Postinfectious vasculitis (evidence level L5). Approved use: Acute bacterial skin and skin structure infections (ABSSSI) in adults…"
monitor_inn: "Dalbavancin"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "otitis externa", "ophthalmic herpes zoster", "infectious mononucleosis", "orbital cellulitis"]
---

# Dalbavancin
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

## Dalbavancin: From Acute Bacterial Skin Infections to Postinfectious Vasculitis
{: .text-alpha }

## One-Sentence Summary

Dalbavancin is a lipoglycopeptide antibiotic originally used to treat acute bacterial skin and skin structure infections (ABSSSI).
The TxGNN model predicts it may be effective for **postinfectious vasculitis**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute bacterial skin and skin structure infections (ABSSSI) in adults and paediatric patients from birth |
| Predicted New Indication | Postinfectious vasculitis |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for dalbavancin: "Dalbavancin is an antibacterial drug. […] Dalbavancin, a semisynthetic lipoglycopeptide, interferes with cell wall synthesis by binding to the D-alanyl-D-alanine terminus of the stem pentapeptide in nascent cell wall peptidoglycan, thus preventing cross-linking. Dalbavancin is bactericidal in vitro against Staphylococcus aureus and Streptococcus pyogenes at concentrations similar to those sustained throughout treatment in humans treated according to the recommended dosage regimen." ([DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c), label version 2025-01-13; accessed 2026-11-19.) Based on its drug class, dalbavancin is a lipoglycopeptide that inhibits cell wall synthesis in Gram-positive bacteria. Its efficacy has been established in ABSSSI.

Postinfectious vasculitis is largely immune-mediated. Antibacterial activity offers no clear mechanistic rationale beyond eradicating a possible triggering Gram-positive infection. The high TxGNN score is a computational prediction only and should not be read as evidence of efficacy.

Other predictions in the same list are mostly weak. Several involve viruses (ophthalmic herpes zoster, infectious mononucleosis) or a protozoan parasite (Chagas cardiomyopathy), which dalbavancin does not target. Infection-related hemolytic uremic syndrome is typically caused by Gram-negative Shiga toxin-producing *E. coli*, which dalbavancin does not cover, and antibiotics are generally avoided there. The most biologically plausible alternative is **orbital cellulitis** (score 0.9902). It is commonly caused by *S. aureus* (including MRSA) and streptococci, which dalbavancin covers, and it is close to the approved ABSSSI indication. It is flagged as a research question, but it also has no clinical evidence in the compiled data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002840 | Xydalba | dalbavancin hydrochloride | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-dalbavancin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Xydalba (EMA product number EMEA/H/C/002840), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Xydalba is indicated for the treatment of acute bacterial skin and skin structure infections (ABSSSI) in adults and paediatric patients from birth (see sections 4.4 and 5.1).
> Consideration should be given to official guidance on the appropriate use of antibacterial agents.

Source: [Xydalba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xydalba-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002840; product information updated 20/11/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-dalbavancin-1 -->

## Safety Considerations

- **Drug Interactions**: Three moderate-level interactions were identified (DDInter):
  - Picosulfuric acid
  - Ethinylestradiol
  - Mycophenolic acid

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature (evidence level L5), and the mechanism is weak because postinfectious vasculitis is largely immune-mediated rather than driven by active Gram-positive infection.

<!-- review:begin eu-lic-20261031-dalbavancin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction has no supporting trials or literature (evidence level L5), and the mechanism is weak because postinfectious vasculitis is largely immune-mediated rather than driven by active Gram-positive infection. The product's only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-dalbavancin-1 -->

**To proceed, the following is needed:**
- Mechanism of action data for dalbavancin
- Warnings and contraindications from the SmPC, to allow safety screening
- A literature and trial search for postinfectious vasculitis, and a documented link to a Gram-positive trigger
- Consideration of prioritizing orbital cellulitis, with studies of orbital tissue penetration and paediatric use

<!-- review:begin eu-lic-20261106-dalbavancin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Consideration of prioritizing orbital cellulitis, with studies of orbital tissue penetration and paediatric use / Clarification of the regulatory status of the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-dalbavancin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of the regulatory status of the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Xydalba added as a quotation | Added a sourced section | [Xydalba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/xydalba-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

