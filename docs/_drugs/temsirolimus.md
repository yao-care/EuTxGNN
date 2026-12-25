---
layout: default
title: Temsirolimus
parent: AI Predictions (L5)
nav_order: 598
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Temsirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
description: "Temsirolimus: predicted new indication Liposarcoma (evidence level L5). Approved use: Renal-cell carcinoma Torisel is indicated for the first-line treatmen…"
---

# Temsirolimus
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

## Temsirolimus: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Temsirolimus was originally authorised in the EU for advanced renal-cell carcinoma and relapsed or refractory mantle-cell lymphoma.
The TxGNN model predicts it may be effective for **liposarcoma**,
but only **2 indirect clinical trials** (mixed sarcoma populations, combination regimens) and **1 review article** currently relate to this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Renal-cell carcinoma Torisel is indicated for the first-line treatment of adult patients with advanced renal-cell carcinoma (RCC) who have at least three of six prognostic risk factors. Mantle-cell lymphoma Torisel is indicated for the treatment of adult patients with relapsed and / or refractory ma |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 (see note below) |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

*Note on the evidence level: the data compiled for this report assign L2 to liposarcoma, but this is generous. The two Phase 1/2 and Phase 2 trials enrolled mixed sarcoma populations and combination regimens, and no completed Phase 2/3 RCT is specific to liposarcoma. In practice the evidence is closer to indirect and exploratory.*

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for temsirolimus: "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), label version 2020-03-30; accessed 2026-11-19.) Temsirolimus is a known mTOR inhibitor, and its efficacy in advanced renal-cell carcinoma and mantle-cell lymphoma has led to regulatory approval.

The PI3K/AKT/mTOR pathway is commonly activated in soft tissue sarcomas, including liposarcoma subtypes such as MDM2/CDK4-amplified well-differentiated and dedifferentiated disease. This gives a plausible mechanistic reason to test an mTOR inhibitor in this setting.

The supporting evidence is still indirect. The listed trials enrolled mixed sarcoma populations rather than liposarcoma specifically, so subtype-specific efficacy has not been established. The high TxGNN score should be read as a hypothesis, not as proof of benefit.

<!-- review:begin eu-lic-20261106-temsirolimus-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The only EU authorisation is recorded as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-temsirolimus-1 -->

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/Phase 2 | Completed | 24 | Temsirolimus plus liposomal doxorubicin in recurrent advanced soft tissue and bone sarcomas. It aimed to identify a safe dose and assess efficacy. Liposarcoma may be among the enrolled histologies, but the drug-specific contribution is unclear. |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | Completed | 46 | Cixutumumab plus temsirolimus in a pediatric population with recurrent or refractory solid tumours, including sarcoma. Its applicability to adult liposarcoma is limited. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bulletin du Cancer | Reviews targeted treatments for rare connective tissue tumours and sarcomas, grouped by molecular subtype. It is not specific to temsirolimus in liposarcoma. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000799 | Torisel | temsirolimus | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-temsirolimus-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Torisel (EMA product number EMEA/H/C/000799), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Renal cell carcinoma
> Torisel is indicated for the first-line treatment of adult patients with advanced renal cell carcinoma (RCC) who have at least three of six prognostic risk factors (see section 5.1).

Source: [Torisel — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/torisel-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000799; product information updated 08/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-temsirolimus-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (mTOR inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

Label-based warnings and contraindications were not available in the data compiled for this report. Please refer to the SmPC for safety information.

- **Contraindication signals from the knowledge graph (not label text):** The TxGNN knowledge graph links temsirolimus to contraindication edges with kidney disease, liver disease, gallbladder disease, hyperglycaemia and diabetes (including diabetic ketoacidosis), hyperlipidaemia (including familial), stroke and cerebrovascular disorders, cerebral infarction, hyperbilirubinaemia (including Gilbert syndrome), interstitial lung disease, and several brain tumours (including astrocytoma subtypes and oligodendroglial tumour). These need confirmation against the official label.
- **Drug interactions:** The query returned 100 interactions in total. Major-level interactions among those listed include:
  - Amphotericin B (including the lipid complex)
  - Dexamethasone
  - Clarithromycin

  Moderate-level interactions include antidiabetic drugs (metformin, pioglitazone, acarbose, alogliptin, albiglutide, canagliflozin, dapagliflozin, chlorpropamide) and corticosteroids (hydrocortisone, triamcinolone, betamethasone, budesonide), as well as aprepitant, cimetidine, mesalazine and balsalazide.
- This is relevant to intestinal and retroperitoneal sites.

## Other Predicted Indications (for Context)

| Predicted Indication | TxGNN Score | Evidence Level | Evidence Summary |
|------|------|------|------|

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mTOR rationale for soft tissue sarcoma is plausible, but the available trials are mixed-population, combination-based and not specific to liposarcoma. No liposarcoma-specific efficacy data exist. Label-level safety data are missing. Clinical development is not supported on the current evidence, though liposarcoma remains a reasonable research question.

<!-- review:begin eu-lic-20261106-temsirolimus-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Temsirolimus's EU authorisation is cancelled, and label-level safety data are missing." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-temsirolimus-3 -->

**To proceed, the following is needed:**
- Subtype-level (liposarcoma) results from NCT00949325 and the published soft-tissue sarcoma Phase 2 data
- Mechanism of action data (MOA) from DrugBank
- Warnings and contraindications from the EMA package insert, which are a blocking gap for safety screening
- Review of the knowledge-graph contraindication signals and the major drug interactions, especially bowel perforation risk
- Clarification of the regulatory route for any new use

<!-- review:begin eu-lic-20261106-temsirolimus-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of why the EU authorisation was cancelled, and of the regulatory route for any new use" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-temsirolimus-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorisation is recorded as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "of why the EU authorisation was cancelled, and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Temsirolimus's EU authorisation is cancelled, and l" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Torisel added as a quotation | Added a sourced section | [Torisel — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/torisel-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

