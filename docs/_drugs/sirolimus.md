---
layout: default
title: Sirolimus
parent: AI Predictions (L5)
nav_order: 565
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Sirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus: predicted new indication Liposarcoma (evidence level L5). Approved use: Hyftor is indicated for the treatment of facial angiofibroma associat…"
---

# Sirolimus
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Sirolimus: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Sirolimus is an mTOR inhibitor used in transplant medicine and for certain rare tuberous-sclerosis-related conditions. The TxGNN model predicts it may be effective for **liposarcoma**, but the evidence is currently limited to **1 registered Phase 2 trial without available results** and **no published study that tests sirolimus in liposarcoma**, so this remains a model-based prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyftor is indicated for the treatment of facial angiofibroma associated with tuberous sclerosis complex in adults and paediatric patients aged 6 years and older.; Rapamune is indicated for the prophylaxis of organ rejection in adult patients at low to moderate immunological risk receiving a renal tr |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sirolimus: "Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex." ([DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf), label version 2026-09-09; accessed 2026-11-19.) Based on general knowledge, sirolimus inhibits mTOR, a kinase that sits in the PI3K/AKT/mTOR signalling pathway. This pathway is frequently dysregulated in soft tissue sarcomas, including liposarcoma, and mouse models suggest that mTOR inhibition can slow tumour growth.

This gives a plausible biological rationale for the prediction. However, the available literature on sarcoma consists mainly of general reviews of targeted therapies and of studies on cancer risk in renal transplant patients. These offer only indirect support, and none of them shows that sirolimus works in liposarcoma.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | Completed | 70 | Single-arm, multicentre trial of sirolimus plus cyclophosphamide in metastatic or unresectable myxoid liposarcoma and chondrosarcoma. No results are available in the data compiled for this report. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | J Am Soc Nephrol | In renal transplant recipients, sirolimus after early cyclosporine withdrawal reduced cancer risk. This is not a liposarcoma study. |
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | Overview of novel therapeutics in soft tissue sarcoma. Indirect support only. |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Curr Opin Oncol | Review of molecular-targeted agents in advanced sarcomas. Indirect support only. |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bull Cancer | Review of targeted treatment of rare connective tissue tumours and sarcomas. |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Review | Transplant Proc | Cancer screening in renal transplant patients on long-term immunosuppression. Not specific to liposarcoma. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000273 | Rapamune | sirolimus | Valid |
| EMEA/H/C/005896 | Hyftor | sirolimus | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-sirolimus-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Hyftor (EMA product number EMEA/H/C/005896), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hyftor is indicated for the treatment of facial angiofibroma associated with tuberous sclerosis complex in adults and paediatric patients aged 6 years and older.

Source: [Hyftor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/hyftor-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005896; product information updated 06/08/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-sirolimus-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction data. Examples of those rated Major include amphotericin B, mesalazine, balsalazide and clarithromycin. Examples rated Moderate include corticosteroids such as hydrocortisone and dexamethasone, several antidiabetic drugs (metformin, pioglitazone, acarbose), and aprepitant and cimetidine.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only study of sirolimus in liposarcoma is a single-arm Phase 2 trial with no available results, and the supporting literature is indirect. The prediction therefore rests mainly on the model score and a plausible mTOR-pathway rationale.

**To proceed, the following is needed:**
- Published or posted results from NCT02821507, including response and survival data
- Detailed mechanism-of-action data
- A review of the safety profile in a sarcoma population, including the interaction burden with commonly co-administered drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Hyftor added as a quotation | Added a sourced section | [Hyftor — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/hyftor-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

