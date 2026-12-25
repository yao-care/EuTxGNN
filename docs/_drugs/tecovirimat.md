---
layout: default
title: Tecovirimat
parent: AI Predictions (L5)
nav_order: 591
evidence_level: L5
indication_count: 10
monitor_inn: "Tecovirimat"
predicted_indications: ["hordeolum", "vibrio infectious disease", "Klebsiella infectious disease", "noma", "coinfection", "escherichia coli infection", "hookworm infectious disease", "mumps infectious disease", "polyomavirus infectious disease", "Proteus infectious disease"]
last_modified_at: 2026-12-25
description: "Tecovirimat: predicted new indication Hordeolum (evidence level L5). Approved use: Smallpox…"
---

# Tecovirimat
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

## Tecovirimat: From Smallpox, Monkeypox and Cowpox to Hordeolum
{: .text-alpha }

## One-Sentence Summary

Tecovirimat is an antiviral that has been licensed in the EU (current status: see the Quick Overview and the table under EU Market Information) for smallpox, monkeypox and cowpox, and for complications of vaccinia virus replication after smallpox vaccination.
The TxGNN model's top-ranked prediction is **hordeolum** (a stye of the eyelid), but **no clinical trials and no publications** support it, and the proposed use has no plausible antiviral target.
The prediction is therefore a purely computational signal that should be put on hold.

<!-- review:begin eu-lic-20261201e-tecovirimat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "an antiviral licensed in the EU for" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-tecovirimat-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Smallpox, monkeypox and cowpox in adults and children weighing at least 13 kg; complications of vaccinia virus replication after smallpox vaccination |
| Predicted New Indication | Hordeolum |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tecovirimat as: Envelope phospholipase OPG057 inhibitor ([ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073), CC BY-SA 3.0; accessed 2026-11-19.) Based on the mechanistic assessment that was provided, tecovirimat targets the orthopoxvirus VP37 envelope protein (p37), which blocks formation of extracellular enveloped virions. This activity is specific to orthopoxviruses.

Hordeolum is a localised, usually staphylococcal bacterial infection of an eyelid gland. It has no orthopoxvirus target, and no antibacterial activity of tecovirimat has been established. The high TxGNN score (0.9966, rank 3798) reflects a network-based association and is not supported by any trial, publication or mechanistic rationale. The same holds for the other top-ranked predictions (for example vibrio, Klebsiella and Proteus infections, noma, hookworm, mumps and polyomavirus infections), which are also unsupported.

Of the ten predictions, "coinfection" (rank 5) is the only one with substantial literature. That literature mostly describes mpox, an existing approved indication, occurring alongside HIV or other infections. It is indirect evidence for the existing indication, not support for a new one.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for hordeolum.

---

## Literature Evidence

Currently no related literature available for hordeolum.

For context, the literature found for the non-specific "coinfection" prediction (rank 5) concerns mpox treated with tecovirimat in patients with HIV and other infections. Examples include:

- PMID 42521123, a prospective multicentre case series in Japan on mpox virologic dynamics during tecovirimat treatment
- PMID 38226256, a case report of cardiac complications in an HIV patient treated with tecovirimat

These do not address hordeolum.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005248 | Tecovirimat SIGA | tecovirimat | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-tecovirimat-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tecovirimat SIGA (EMA product number EMEA/H/C/005248), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Tecovirimat SIGA is indicated for the treatment of the following viral infections in adults and children with body weight at least 13 kg:
> o Smallpox o Cowpox

Source: [Tecovirimat SIGA — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tecovirimat-siga-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005248; product information updated 17/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tecovirimat-1 -->

## Safety Considerations

Please refer to the SmPC for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The hordeolum prediction rests only on a model score. There are no trials or publications, and tecovirimat's orthopoxvirus-specific mechanism gives no reason to expect activity against a bacterial eyelid infection. Under the evidence rules, it stays at L5.

**To proceed, the following is needed:**
- Any preclinical or clinical data showing activity of tecovirimat in hordeolum or bacterial eyelid infection
- Detailed mechanism-of-action data and a plausible biological link to the predicted disease
- Review of the SmPC warnings, contraindications and drug interactions, which are not available in the data compiled for this report
- Confirmation of route and formulation suitability for an ocular or eyelid indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073) |
| 2026-12-01 | "an antiviral licensed in the EU for" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tecovirimat SIGA added as a quotation | Added a sourced section | [Tecovirimat SIGA — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tecovirimat-siga-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

