---
layout: default
title: Pertuzumab
parent: AI Predictions (L5)
nav_order: 483
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Pertuzumab"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab: predicted new indication Ectomesenchymoma (evidence level L5). Approved use: Metastatic Breast Cancer: Perjeta is indicated for use in combination…"
---

# Pertuzumab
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## One-Sentence Summary

Pertuzumab is an anti-HER2 antibody, originally used for HER2-positive metastatic and early breast cancer (in combination with trastuzumab and chemotherapy).
This is best understood as a subpopulation of the already approved HER2-positive indication rather than a truly new disease, and efficacy depends on HER2 status, not progesterone receptor (PR) status.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic Breast Cancer: Perjeta is indicated for use in combination with trastuzumab and docetaxel in adult patients with HER2-positive metastatic or locally recurrent unresectable breast cancer, who have not received previous anti-HER2 therapy or chemotherapy for their metastatic disease. Neoadju |
| Predicted New Indication | Ectomesenchymoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 4 of 4) |
| Number of Authorizations | 4 (valid: 4) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pertuzumab: "Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)." ([DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff), label version 2026-04-30; accessed 2026-11-19.) Based on known information, pertuzumab binds HER2 and blocks its heterodimerization with partners such as HER3 and EGFR. It is additive with trastuzumab, and its efficacy in HER2-positive breast cancer is established.

HER2-positive tumors that also express PR (HR+/HER2+) are covered by this mechanism. Crosstalk between HER2 and hormone receptor signaling supports combining anti-HER2 therapy with endocrine therapy, as tested in the WSG-TP-II trial. The prediction is therefore reasonable only for the HER2-positive subset of PR-positive disease. Most PR-positive breast cancers are HER2-negative, and for them there is no clear mechanistic rationale.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Randomized, double-blind equivalence trial of the pertuzumab biosimilar QL1209 vs reference pertuzumab, each with trastuzumab and docetaxel, in early or locally advanced HER2-positive, ER/PR-negative breast cancer. It is a biosimilar comparison, not direct evidence for PR-positive disease. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT (Phase 2) | Lancet Oncol | NeoSphere 5-year analysis: neoadjuvant pertuzumab + trastuzumab + docetaxel in HER2-positive breast cancer, reporting progression-free survival, disease-free survival and safety |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT (Phase 2) | Ann Oncol | WSG-ADAPT HER2+/HR-: 12 weeks of neoadjuvant trastuzumab + pertuzumab with or without weekly paclitaxel |
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | RCT (Phase 3) | Br J Cancer | QL1209 pertuzumab biosimilar equivalence trial in neoadjuvant HER2-positive, ER/PR-negative breast cancer |
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | RCT | J Clin Oncol | WSG TP-II survival analysis: neoadjuvant trastuzumab + pertuzumab + endocrine therapy vs chemotherapy in HR+/HER2+ early breast cancer |
| [37166817](https://pubmed.ncbi.nlm.nih.gov/37166817/) | 2023 | RCT | JAMA Oncol | WSG-TP-II: endocrine therapy plus dual HER2 blockade vs de-escalated chemotherapy in HR+/HER2+ early breast cancer |
| [41401771](https://pubmed.ncbi.nlm.nih.gov/41401771/) | 2026 | Phase 3 RCT | ESMO Open | TQB2440 pertuzumab biosimilar equivalence trial in HER2-positive, ER/PgR-negative early or locally advanced breast cancer |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guideline | J Clin Oncol | ASCO guideline update on systemic therapy for advanced HER2-positive breast cancer |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Review | Cancer Treat Rev | Review of HR+/HER2+ breast cancer, including cross-talk between HER2 and hormone receptor pathways |
| [26321480](https://pubmed.ncbi.nlm.nih.gov/26321480/) | 2015 | Review | Breast | Biology of luminal HER2 vs HER2-enriched subtypes and therapeutic implications |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Review | Breast Cancer | Signaling pathway interactions and clinical translation in HR+/HER2+ breast cancer |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002547 | Perjeta | pertuzumab | Valid |
| EMEA/H/C/006583 | Poherdy | pertuzumab | Valid |
| EMEA/H/C/006844 | Pebrilzo | pertuzumab | Valid |
| EMEA/H/C/005386 | Phesgo | pertuzumab; trastuzumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-pertuzumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Pebrilzo (EMA product number EMEA/H/C/006844), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Early breast cancer
> Pebrilzo is indicated for use in combination with trastuzumab and chemotherapy in:
> • the neoadjuvant treatment of adult patients with HER2-positive, locally advanced, inflammatory, or early stage breast cancer at high risk of recurrence (see section 5.1)
> • the adjuvant treatment of adult patients with HER2-positive early breast cancer at high risk of recurrence (see section 5.1)

Source: [Pebrilzo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pebrilzo-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006844; product information updated 26/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-pertuzumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-HER2 monoclonal antibody); it is not a conventional cytotoxic agent, but is given with cytotoxic chemotherapy such as docetaxel |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions. Cardiac function monitoring is commonly performed with anti-HER2 combinations, as in the cardiac safety studies TRYPHAENA and BERENICE. |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: Idelalisib (moderate interaction, DDInter). The pharmacology data also confirm that pertuzumab targets the HER2 receptor (ERBB2).

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A completed Phase 3 trial and multiple randomized studies, including NeoSphere, WSG-TP-II and PERTAIN, support pertuzumab-based therapy in HER2-positive disease, including the PR-positive subset. However, this is not a true repurposing case: it falls within the approved HER2-positive indication, and the only Phase 3 trial is a biosimilar equivalence study in ER/PR-negative patients. Use should be restricted to confirmed HER2-positive disease.

**To proceed, the following is needed:**
- Confirmation of HER2-positive status as a mandatory eligibility criterion; PR status alone does not indicate benefit
- Mechanism of action data and package insert warnings and contraindications (currently missing, and the missing safety data is a blocking gap for safety screening)
- Clarification of EU regulatory status
- Cardiac safety monitoring plan for dual HER2 blockade combined with chemotherapy
- Review of the other predictions: "normal breast-like subtype," "luminal A or B," and the non-breast tumors lack supporting trials or a clear HER2-based rationale, and should remain on Hold or be treated as research questions

<!-- review:begin eu-lic-20261106-pertuzumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of EU regulatory status, since the only EU authorization on record is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-pertuzumab-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "since the only EU authorization on record is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Pebrilzo added as a quotation | Added a sourced section | [Pebrilzo — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pebrilzo-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

