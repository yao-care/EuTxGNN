---
layout: default
title: Axitinib
parent: Medium Evidence (L3-L4)
nav_order: 76
evidence_level: L4
indication_count: 4
monitor_inn: "Axitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax"]
last_modified_at: 2026-12-25
description: "Axitinib: predicted new indication liposarcoma (evidence level L4). Approved use: Axitinib Accord is indicated for the treatment of adult patients with…"
---

# Axitinib
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **4** 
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

## Axitinib: Tyrosine kinase inhibitor (VEGFR/PDGFR) → liposarcoma
{: .text-alpha }

## One-Sentence Summary

Axitinib is an oral kinase inhibitor that blocks tumour blood-vessel growth signalling.
The TxGNN model predicts it may be effective for **liposarcoma**,
but there are currently **no registered clinical trials** and only **1 preclinical publication** supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Axitinib Accord is indicated for the treatment of adult patients with advanced renal cell carcinoma (RCC) after failure of prior treatment with sunitinib or a cytokine.; Inlyta is indicated for the treatment of adult patients with advanced renal cell carcinoma (RCC) after failure of prior treatment  |
| Predicted New Indication | liposarcoma |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L4 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for axitinib: "Axitinib has been shown to inhibit receptor tyrosine kinases including vascular endothelial growth factor receptors (VEGFR)-1, VEGFR-2, and VEGFR-3 at therapeutic plasma concentrations. These receptors are implicated in pathologic angiogenesis, tumor growth, and cancer progression." ([DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338), label version 2026-03-12; accessed 2026-11-19.) Axitinib is generally known as an inhibitor of VEGF and PDGF receptor kinases, which drive tumour angiogenesis.

A preclinical study screened approved targeted drugs and chemotherapeutics against myxoid liposarcoma cell lines. Agents targeting angiogenesis showed antitumour activity, and axitinib showed antiangiogenic and antitumorigenic effects. This is consistent with an antiangiogenic mechanism being relevant in this soft-tissue sarcoma.

This evidence is indirect and limited to laboratory models. It addresses myxoid liposarcoma, one subtype, and no human efficacy data are available. Liposarcoma is also a heterogeneous group of tumours, so the finding may not carry over to other subtypes.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27822137](https://pubmed.ncbi.nlm.nih.gov/27822137/) | 2016 | Preclinical (in vitro/in vivo) | Sarcoma | Axitinib showed antiangiogenic and antitumorigenic activity in myxoid liposarcoma models, identified in a screen of targeted and chemotherapeutic agents on cell lines |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002406 | Inlyta | axitinib | Valid |
| EMEA/H/C/006206 | Axitinib Accord | axitinib | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-axitinib-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Axitinib Accord (EMA product number EMEA/H/C/006206), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Axitinib Accord is indicated for the treatment of adult patients with advanced renal cell carcinoma (RCC) after failure of prior treatment with sunitinib or a cytokine.

Source: [Axitinib Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/axitinib-accord-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006206; product information updated 11/09/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-axitinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening. The main ones listed here are:
  - **Major**: clarithromycin, dexamethasone
  - **Moderate**: aprepitant, clotrimazole, miconazole, naltrexone
  - **Minor**: acid-reducing agents and antacids, including famotidine, ranitidine, cimetidine, nizatidine, rabeprazole, esomeprazole, lansoprazole, dexlansoprazole, aluminium hydroxide, calcium carbonate, magnesium salts and magaldrate

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a single preclinical study in one liposarcoma subtype, with no clinical trials and no human efficacy data. The high model score alone is not enough to move forward.

**To proceed, the following is needed:**
- Clinical data in liposarcoma patients (case series or early-phase trials), ideally by subtype
- Further preclinical confirmation across liposarcoma subtypes
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC, and a safety review for this patient population
- Review of the major interactions (clarithromycin, dexamethasone) for use in sarcoma care

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Axitinib Accord added as a quotation | Added a sourced section | [Axitinib Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/axitinib-accord-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

