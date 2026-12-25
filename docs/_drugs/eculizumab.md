---
layout: default
title: Eculizumab
parent: AI Predictions (L5)
nav_order: 207
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Eculizumab: predicted new indication Cyclic hematopoiesis (evidence level L5). Approved use: Paroxysmal nocturnal haemoglobinuria (PNH) and atypical haemolytic ur…"
monitor_inn: "Eculizumab"
predicted_indications: ["cyclic hematopoiesis", "autosomal recessive severe congenital neutropenia due to JAGN1 deficiency", "X-linked severe congenital neutropenia", "congenital neutropenia-myelofibrosis-nephromegaly syndrome", "adult idiopathic neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "autosomal recessive severe congenital neutropenia due to CSF3R deficiency", "severe congenital neutropenia", "primary release disorder of platelets"]
---

# Eculizumab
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

## Eculizumab: From Paroxysmal Nocturnal Haemoglobinuria to Cyclic Hematopoiesis
{: .text-alpha }

## One-Sentence Summary

Eculizumab is a complement C5 inhibitor, originally used to treat paroxysmal nocturnal haemoglobinuria (PNH) and atypical haemolytic uremic syndrome (aHUS).
The TxGNN model predicts it may be effective for **cyclic hematopoiesis** (cyclic neutropenia), but **no clinical trials** and **no publications** specific to this disease are currently available, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Paroxysmal nocturnal haemoglobinuria (PNH) and atypical haemolytic uremic syndrome (aHUS) in adults and children |
| Predicted New Indication | Cyclic hematopoiesis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eculizumab: "Eculizumab, the active ingredient in SOLIRIS, is a monoclonal antibody that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a and C5b and preventing the generation of the terminal complement complex C5b-9. SOLIRIS inhibits terminal complement-mediated intravascular hemolysis in PNH patients and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722), label version 2026-07-08; accessed 2026-11-19.) Eculizumab is known as a C5 complement inhibitor, and its efficacy in complement-mediated diseases (PNH, aHUS, refractory generalized myasthenia gravis, NMOSD) is established.

Cyclic hematopoiesis (cyclic neutropenia) is typically caused by ELANE mutations and is not primarily a complement-mediated disease. No plausible complement-related mechanism is supported by the available data. The very high TxGNN score (0.9997, model rank 595) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as evidence of efficacy.

The other top-ranked predictions (various congenital neutropenias, adult idiopathic neutropenia, primary immunodeficiency due to p14 deficiency, primary release disorder of platelets) share the same weakness: they involve defects in myeloid maturation, chemokine/G-CSF signalling or platelet function rather than terminal complement activity. Blocking C5 also increases the risk of serious meningococcal infection, which is a particular concern in neutropenic or immunodeficient patients.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No publications specific to cyclic hematopoiesis were found. The literature retrieved for the lower-ranked predictions is mostly general eculizumab-indication material (PNH, aHUS/thrombotic microangiopathy, myasthenia gravis, CD59 deficiency) and does not address the predicted new indications. It is therefore not listed here.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000791 | Soliris | Eculizumab | Valid |
| EMEA/H/C/005652 | Bekemv | Eculizumab | Valid |
| EMEA/H/C/006036 | Epysqli | Eculizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-eculizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Bekemv (EMA product number EMEA/H/C/005652), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> BEKEMV is indicated in adults and children for the treatment of
> - Paroxysmal nocturnal haemoglobinuria (PNH). Evidence of clinical benefit is demonstrated in patients with haemolysis with clinical symptom(s) indicative of high disease activity, regardless of transfusion history (see section 5.1).

Source: [Bekemv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bekemv-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005652; product information updated 26/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-eculizumab-1 -->

## Cytotoxicity

Eculizumab is a monoclonal antibody against complement C5, not a cytotoxic antineoplastic drug, so this section does not apply.

## Safety Considerations

- **Drug Interactions**: Four minor interactions were identified, all with human immunoglobulin G preparations (intravenous, subcutaneous, intramuscular, and combined intravenous/subcutaneous).
- **Infection risk (from the mechanism of C5 inhibition)**: Terminal complement blockade raises the risk of serious meningococcal infection, which would be a particular concern in neutropenic or immunodeficient patients.

Please refer to the SmPC for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. There are no clinical trials or targeted literature, and there is no plausible complement-driven mechanism for cyclic hematopoiesis. The evidence level is L5. The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information.

<!-- review:begin eu-lic-20261201s-eculizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "In addition, all three EU marketing authorizations are currently valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-eculizumab-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence for complement involvement in cyclic hematopoiesis (ELANE-related neutropenia)
- Mechanism of action data for the drug
- Warnings and contraindications from the SmPC, followed by a safety review that addresses meningococcal infection risk in neutropenic patients
- Clarification of the current availability of the product
- Preclinical or early clinical data before any further consideration

<!-- review:begin eu-lic-20261106-eculizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and the current availability of the product" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-eculizumab-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722) |
| 2026-12-01 | “all three EU authorizations currently valid” → pointer to Quick Overview and table | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Bekemv added as a quotation | Added a sourced section | [Bekemv — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/bekemv-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

