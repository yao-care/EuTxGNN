---
layout: default
title: Parecoxib
parent: Medium Evidence (L3-L4)
nav_order: 467
drugbank_id: DB08439
evidence_level: L3
indication_count: 3
last_modified_at: 2026-12-25
description: "Parecoxib: predicted new indication Migraine disorder (evidence level L3). Approved use: Short-term treatment of postoperative pain in adults"
monitor_inn: "Parecoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension"]
---

# Parecoxib
{: .fs-9 }

Evidence Level: **L3** | Predicted Indications: **3** 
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

## Parecoxib: From Postoperative Pain to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Parecoxib is an injectable COX-2 inhibitor (a prodrug of valdecoxib), originally authorised in the EU for short-term treatment of postoperative pain in adults.
The TxGNN model predicts it may be effective for **migraine disorder**.
Support is limited: **0 registered clinical trials** and **1 clinical comparison study** (a 2011 pilot study), plus preclinical work on related migraine entries.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Short-term treatment of postoperative pain in adults |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L3 |
| EU Market Status | Marketed (valid licences: 1 of 3) |
| Number of Authorizations | 3 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Parecoxib is a prodrug of valdecoxib, a selective COX-2 inhibitor. ChEMBL (EMBL-EBI) records the mechanism of action of parecoxib as: Cyclooxygenase-2 inhibitor ([ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690), CC BY-SA 3.0; accessed 2026-11-19.) The class mechanism is well established: COX-2 inhibition reduces prostaglandin synthesis, giving analgesic and anti-inflammatory effects. This is how the drug relieves postoperative pain.

Migraine involves pain and neurogenic inflammation in the trigeminal system. Preclinical work (PMID 21394197) shows that IL-1β stimulates COX-2-dependent PGE2 synthesis and CGRP release in rat trigeminal ganglia cells. In a rat model of trigeminovascular activation, parecoxib affected plasma protein extravasation and c-fos expression (PMID 16492237). This offers a plausible mechanistic bridge from pain relief to acute migraine treatment.

The clinical signal is thin. A 2011 pilot study compared intravenous parecoxib 40 mg with oral rizatriptan and subcutaneous sumatriptan in acute migraine attacks. Its design could not be confirmed from the title alone, and no registered trials were found.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21996647](https://pubmed.ncbi.nlm.nih.gov/21996647/) | 2011 | Clinical comparative pilot study | Clinical Neuropharmacology | Compared IV parecoxib 40 mg, oral rizatriptan 10 mg and subcutaneous sumatriptan in acute migraine attacks |
| [16492237](https://pubmed.ncbi.nlm.nih.gov/16492237/) | 2006 | Preclinical (rat) | Headache | Parecoxib affected meningeal plasma protein extravasation and c-fos expression in a trigeminovascular model |
| [21394197](https://pubmed.ncbi.nlm.nih.gov/21394197/) | 2011 | Preclinical (rat cells) | PLoS One | IL-1β stimulates COX-2-dependent PGE2 synthesis and CGRP release in trigeminal ganglia cells |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000381 | Dynastat | parecoxib sodium | Valid |
| EMEA/H/C/000380 | Xapit | parecoxib | Withdrawn |
| EMEA/H/C/000382 | Rayzon | parecoxib | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-parecoxib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dynastat (EMA product number EMEA/H/C/000381), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> For the short-term treatment of postoperative pain in adults.
> The decision to prescribe a selective cyclooxygenase-2 (COX-2) inhibitor should be based on an assessment of the individual patient's overall risks (see sections 4.3 and 4.4).

Source: [Dynastat — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dynastat-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000381; product information updated 05/03/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-parecoxib-1 -->

## Safety Considerations

- **Class cardiovascular risk**: Literature on COX-2 inhibitors describes increased risk of myocardial infarction and stroke with long-term use, and valdecoxib (the active metabolite) has been linked to serious skin reactions. This weighs on any chronic or repeated use, such as migraine.

Please refer to the SmPC for full warnings, contraindications and drug interaction information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high and a plausible trigeminovascular mechanism exists. However, the clinical evidence is a single pilot comparison of unconfirmed design, there are no registered trials. The class carries known cardiovascular and skin safety concerns, which matter for a recurrent condition such as migraine.

<!-- review:begin eu-lic-20261106-parecoxib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "However, the clinical evidence is a single pilot comparison of unconfirmed design, there are no registered trials, and the EU authorisation is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-parecoxib-1 -->

**To proceed, the following is needed:**
- Full review of the 2011 pilot study (design, sample size, endpoints, outcomes)
- Mechanism-of-action data and the SmPC safety sections (warnings, contraindications)
- Assessment of an injectable perioperative agent against established oral and non-injectable migraine therapies, and confirmation of whether the product remains available
- A registered, controlled trial in acute migraine, with a cardiovascular risk-benefit assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and the EU authorisation is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dynastat added as a quotation | Added a sourced section | [Dynastat — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dynastat-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

