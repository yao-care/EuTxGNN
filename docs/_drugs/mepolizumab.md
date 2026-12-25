---
layout: default
title: Mepolizumab
parent: AI Predictions (L5)
nav_order: 393
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Mepolizumab"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
description: "Mepolizumab: predicted new indication Thrombocytopenia due to immune destruction (evidence level L5). Approved use: Severe eosinophilic asthmaNucala is indicated as an add-on treatment…"
---

# Mepolizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Mepolizumab: Thrombocytopenia due to immune destruction
{: .text-alpha }

## One-Sentence Summary

Mepolizumab is an anti-IL-5 antibody originally used as an add-on treatment for severe eosinophilic asthma and related eosinophilic conditions.
The TxGNN model predicts it may be effective for **thrombocytopenia due to immune destruction**,
but the data compiled for this report contain **0 clinical trials** and only **1 publication** (a single case report) for this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Severe eosinophilic asthmaNucala is indicated as an add-on treatment for severe refractory eosinophilic asthma in adults, adolescents and children aged 6 years and older . Chronic rhinosinusitis with nasal polyps (CRSwNP)Nucala is indicated as an add-on therapy with intranasal corticosteroids for th |
| Predicted New Indication | Thrombocytopenia due to immune destruction |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mepolizumab: "Mepolizumab is an IL-5 antagonist (IgG1 kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Mepolizumab binds to IL-5 with a dissociation constant of 100 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil cell surface." ([DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea), label version 2025-08-06; accessed 2026-11-19.) Based on known information, mepolizumab is an anti-IL-5 monoclonal antibody that depletes eosinophils. Its efficacy in eosinophil-driven diseases (severe eosinophilic asthma, EGPA, HES and CRSwNP) is reflected in its approved indications.

The only supporting report is a single case (PMID 28648630). It describes a steroid-resistant hypereosinophilic immune diathesis that resolved with mepolizumab, together with improvement of a mixed thrombotic microangiopathy. This suggests that immune-mediated cytopenias might improve when eosinophil-driven immune dysregulation is the underlying cause.

This is indirect evidence from one case-level report. There is no evidence that mepolizumab works in primary immune thrombocytopenia (ITP) that is not driven by eosinophilia. The high TxGNN score is a computational prediction only.

Other top-ranked predictions have weaker support:
- **Primary release disorder of platelets**: only a review of HES management, with no direct link.
- **Pseudo-von Willebrand disease, Glanzmann thrombasthenia, autosomal thrombocytopenia with normal platelets**: no plausible IL-5 mechanism.
- **Autoimmune thrombocytopenic, Evans syndrome, mixed-type autoimmune hemolytic anemia**: speculative immunomodulatory rationale only, with no evidence retrieved.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | Case report | Blood Cells Mol Dis | Steroid-resistant hypereosinophilic immune diathesis resolved with mepolizumab, with concomitant improvement of a mixed thrombotic microangiopathy |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003860 | Nucala | Mepolizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-mepolizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Nucala (EMA product number EMEA/H/C/003860), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Severe eosinophilic asthma
> Nucala is indicated as an add-on treatment for severe refractory eosinophilic asthma in adults, adolescents and children aged 6 years and older (see section 5.1).

Source: [Nucala — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nucala-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003860; product information updated 18/09/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-mepolizumab-1 -->

## Safety Considerations

Please refer to the SmPC for safety information. No drug interaction records were found in the data compiled for this report, and no knowledge-graph contraindications were identified.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high computational score and a single indirect case report in an eosinophil-driven setting. There are no clinical trials, and the mechanism is not plausible for most predicted platelet disorders.

<!-- review:begin eu-lic-20261106-mepolizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, and the mechanism is not plausible for most predicted platelet disorders. The EU authorization is also listed as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-mepolizumab-1 -->

**To proceed, the following is needed:**
- Safety information (warnings, contraindications) from the SmPC, since this is currently a blocking gap
- Mechanism of action data to support a mechanistic-link analysis
- Confirmation of the current EU authorization status
- Further evidence on whether any ITP subset is eosinophil-driven, such as case series or a pilot study
- Direct clinical data in immune thrombocytopenia before any further consideration

<!-- review:begin eu-lic-20261106-mepolizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Confirmation of the current EU authorization status, given that it is listed as cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-mepolizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also listed as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given that it is listed as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Nucala added as a quotation | Added a sourced section | [Nucala — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nucala-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

