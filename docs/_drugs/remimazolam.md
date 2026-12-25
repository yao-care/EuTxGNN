---
layout: default
title: Remimazolam
parent: AI Predictions (L5)
nav_order: 517
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Remimazolam: predicted new indication Insomnia (evidence level L5). Approved use: Procedural sedation in adults"
monitor_inn: "remimazolam"
predicted_indications: ["insomnia (disease)", "alcohol withdrawal delirium"]
---

# Remimazolam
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

## Remimazolam: From Procedural Sedation and General Anaesthesia to Insomnia
{: .text-alpha }

## One-Sentence Summary

Remimazolam is an ultra-short-acting intravenous benzodiazepine, originally used for procedural sedation and for induction and maintenance of general anaesthesia in adults.
The TxGNN model predicts it may be effective for **insomnia**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on model output and class-level mechanistic reasoning alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Procedural sedation in adults; intravenous induction and maintenance of general anaesthesia (50 mg) in adults |
| Predicted New Indication | Insomnia |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for remimazolam: "BYFAVO is a benzodiazepine. BYFAVO binds to brain benzodiazepine sites (gamma amino butyric acid type A [GABA A ] receptors), while its carboxylic acid metabolite (CNS7054) has a 300 times lower affinity for the receptor." ([DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f), label version 2025-02-20; accessed 2026-11-19.) Based on class knowledge, remimazolam is a benzodiazepine that acts as a positive allosteric modulator of GABA-A receptors. This is the same mechanism that underlies established benzodiazepine hypnotics, which makes the high TxGNN score biologically plausible.

Sedation and insomnia treatment both rely on enhancing inhibitory GABAergic signalling in the brain. In that sense, the original indication (sedation and anaesthesia) and the predicted indication (insomnia) are pharmacologically related.

However, the drug's pharmacokinetics work against this use. It is given intravenously and is rapidly broken down by tissue esterases, so its duration of action is very short. That profile suits procedural sedation but not sleep maintenance. The data compiled for this report describe no oral or other chronic-use formulation. The link is therefore based on class knowledge rather than on a documented mechanism record.

A second predicted indication, **alcohol withdrawal delirium** (score 0.9930), is also listed. Benzodiazepines are the standard of care for alcohol withdrawal, and remimazolam's rapid onset and offset could in theory allow fast titration in intensive care. This remains a hypothesis with no supporting trials or literature. It would need to be weighed against established agents such as diazepam, lorazepam and phenobarbital, and an ultra-short-acting agent may require continuous infusion to provide the sustained dosing that resistant withdrawal needs.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005246 | Byfavo | remimazolam besilate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-remimazolam-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Byfavo (EMA product number EMEA/H/C/005246), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Remimazolam is indicated in adults for procedural sedation.

Source: [Byfavo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/byfavo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005246; product information updated 22/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-remimazolam-1 -->

## Safety Considerations

- **Drug Interactions**: 54 interactions were identified. Examples of the **Major**-level interactions are:
  - Morphine, including liposomal morphine
  - Codeine
  - Hydrocodone

  These are consistent with additive central nervous system and respiratory depression when combined with opioids.
- **Moderate-level interactions** include:
  - Ethanol
  - Promethazine
  - Chlorpheniramine
  - Cetirizine
  - Metoclopramide
  - Bupropion
  - Dronabinol
  - Nabilone
  - Opium
  - Lidocaine
  - Disulfiram
  - Dextromethorphan

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high and the GABA-A mechanism is plausible for a hypnotic effect. However, there are no clinical trials or publications for insomnia, and the intravenous, ultra-short-acting profile is poorly matched to sleep maintenance.

<!-- review:begin eu-lic-20261031-remimazolam-1 -->

> **Review correction (2026-11-24)**: Originally stated: "However, there are no clinical trials or publications for insomnia, and the intravenous, ultra-short-acting profile is poorly matched to sleep maintenance. The only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-remimazolam-1 -->

**To proceed, the following is needed:**
- Warnings and contraindications from the SmPC, which are currently missing and block safety screening
- Mechanism of action data to support the mechanistic-link analysis
- Evidence that a suitable formulation or dosing route exists for chronic or nightly use
- Preclinical or early clinical data for insomnia, and a comparison with established hypnotics
- A separate assessment of alcohol withdrawal delirium against standard-of-care benzodiazepines and phenobarbital

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Byfavo added as a quotation | Added a sourced section | [Byfavo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/byfavo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

