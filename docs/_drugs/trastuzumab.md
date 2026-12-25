---
layout: default
title: Trastuzumab
parent: AI Predictions (L5)
nav_order: 635
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: predicted new indication Malignant cutaneous granular cell skin tumor (evidence level L5). Approved use: Metastatic breast cancer (MBC) For the treatment of adult patients wi…"
---

# Trastuzumab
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## One-Sentence Summary

Trastuzumab is a HER2-targeted monoclonal antibody, originally used for HER2-positive metastatic and early breast cancer and HER2-positive metastatic gastric cancer.
with **14 clinical trials** and **20 publications** currently linked to this prediction. This is largely an on-label use in HER2-positive disease rather than a true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic breast cancer (MBC) For the treatment of adult patients with HER2-positive MBC: as monotherapy for the treatment of those patients who have received at least two chemotherapy regimens for their metastatic disease. Prior chemotherapy must have included at least an anthracycline and a taxan |
| Predicted New Indication | Malignant cutaneous granular cell skin tumor |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 11 of 11) |
| Number of Authorizations | 11 (valid: 11) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Trastuzumab binds the extracellular domain of HER2, blocks HER2 signalling and mediates antibody-dependent cellular cytotoxicity. According to the Mechanism of Action section of the US FDA-approved prescribing information for trastuzumab: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), label version 2026-06-26; accessed 2026-11-19.) This mechanism is well established.

HER2-positive tumours are frequently also progesterone-receptor (PR) positive (the HER2+/HR+ subtype). These patients are already covered by the approved breast cancer indications, including trastuzumab combined with an aromatase inhibitor for postmenopausal patients with hormone-receptor-positive metastatic disease. Benefit depends on HER2 status, not PR status. The high TxGNN score therefore reflects a real biological and clinical link, but the prediction describes existing use in a HER2-positive subgroup.

Other predicted indications in the same output differ in strength. Predictions for PR-negative breast cancer and luminal A/B breast tumours are similarly on-label when HER2 is confirmed. Predictions for rare tumours (for example ectomesenchymoma, HHV-8-related tumours and middle ear neuroendocrine tumour) rest on the TxGNN model (deep learning) score only, with no supporting trials or literature.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Completed | 3270 | Adjuvant chemotherapy with or without trastuzumab in node-positive or high-risk node-negative breast cancer |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Pertuzumab biosimilar QL1209 plus trastuzumab and docetaxel in HER2-positive, ER/PR-negative early or locally advanced breast cancer |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Completed | 92 | Neoadjuvant chemotherapy with or without trastuzumab |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Completed | 50 | Dose-dense neoadjuvant chemotherapy in HER2-positive breast cancer, hormone receptor negative or positive |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Completed | 36 | Cabozantinib alone or with trastuzumab in breast cancer brain metastases |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Unknown | 34 | Palbociclib, trastuzumab, pyrotinib and fulvestrant in ER/PR-positive, HER2-positive brain metastases |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Completed | 33 | Letrozole plus trastuzumab in ErbB2-positive, ER and/or PR-positive metastatic breast cancer |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recruiting | 30 | Pre-operative neratinib, aromatase inhibitor and trastuzumab in ER-positive, HER2-positive cancers |
| [NCT02774681](https://clinicaltrials.gov/study/NCT02774681) | Phase 2 | Terminated | 12 | Palbociclib in HER2-positive metastatic breast cancer with brain metastasis; stopped early |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Completed | 37 | Everolimus, letrozole and trastuzumab in hormone receptor-positive, HER2-positive advanced breast cancer |

Other linked records (withdrawn trials with no enrolment, a non-interventional brain-function study, and an early-phase platform trial) provide no efficacy evidence. One Phase 3 trial (NCT00053339, trastuzumab with or without tamoxifen) was withdrawn with no participants enrolled.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: abemaciclib plus trastuzumab with or without fulvestrant versus trastuzumab plus chemotherapy in HR-positive, HER2-positive advanced breast cancer |
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere 5-year analysis: neoadjuvant pertuzumab and trastuzumab in HER2-positive breast cancer |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: de-escalation with trastuzumab and pertuzumab ± paclitaxel |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-analysis | N Engl J Med | Risk of recurrence after stopping endocrine therapy at 5 years in ER-positive early breast cancer |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-analysis | Lancet | Overview of randomised trials of chemotherapy and hormonal therapy in early breast cancer |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Multi-cohort analysis | Theranostics | Molecular portraits and trastuzumab responsiveness of ER-positive, PR-positive, HER2-positive (triple-positive) breast cancer |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | HER2 and hormone receptor-positive breast cancer: combining anti-HER2 therapy with aromatase inhibitors |
| [33726508](https://pubmed.ncbi.nlm.nih.gov/33726508/) | 2021 | Review | Future Oncol | Current trends in the treatment of HR+/HER2+ breast cancer, including chemotherapy-free options |
| [26321480](https://pubmed.ncbi.nlm.nih.gov/26321480/) | 2015 | Review | Breast | Biology of luminal HER2 versus HER2-enriched subtypes and therapeutic implications |
| [39631485](https://pubmed.ncbi.nlm.nih.gov/39631485/) | 2024 | Review | Pharmacol Res | Targeted and cytotoxic inhibitors in breast cancer, organised by HER2/HR/ER/PR status |

The pivotal adjuvant trial of trastuzumab with chemotherapy in HER2-positive breast cancer ([16236738](https://pubmed.ncbi.nlm.nih.gov/16236738/), N Engl J Med, 2005) was linked to the luminal A/B prediction rather than this one.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000278 | Herceptin | trastuzumab | Valid |
| EMEA/H/C/002575 | Herzuma | trastuzumab | Valid |
| EMEA/H/C/004323 | Ontruzant | trastuzumab | Valid |
| EMEA/H/C/004361 | Kanjinti | trastuzumab | Valid |
| EMEA/H/C/004463 | Trazimera | trastuzumab | Valid |
| EMEA/H/C/004916 | Ogivri | trastuzumab | Valid |
| EMEA/H/C/005209 | Zercepac | trastuzumab | Valid |
| EMEA/H/C/005769 | Herwenda | trastuzumab | Valid |
| EMEA/H/C/006219 | Dazublys | trastuzumab | Valid |
| EMEA/H/C/006252 | Tuznue | trastuzumab | Valid |
| EMEA/H/C/005386 | Phesgo | pertuzumab; trastuzumab | Valid |

<!-- licenses:end -->

Five further authorizations are on record: Tuznue, Herwenda, Zercepac, Ogivri and Dazublys.

<!-- review:begin eu-lic-20261106-trastuzumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Five further cancelled authorizations are on record: Tuznue, Herwenda, Zercepac, Ogivri and Dazublys." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-trastuzumab-1 -->

---

<!-- review:begin eu-lsmpc-20261225-trastuzumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dazublys (EMA product number EMEA/H/C/006219), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Breast cancer
> Metastatic breast cancer
> Dazublys is indicated for the treatment of adult patients with HER2-positive metastatic breast cancer (MBC):
> - as monotherapy for the treatment of those patients who have received at least two chemotherapy regimens for their metastatic disease. Prior chemotherapy must have included at least an anthracycline and a taxane unless patients are unsuitable for these treatments. Hormone receptor- positive patients must also have failed hormonal therapy unless patients are unsuitable for these treatments.
> - in combination with paclitaxel for the treatment of those patients who have not received chemotherapy for their metastatic disease and for whom an anthracycline is not suitable.

Source: [Dazublys — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dazublys-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/006219; product information updated 29/06/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-trastuzumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-HER2 monoclonal antibody); not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions (risk is mainly from the chemotherapy it is combined with) |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Cardiac function (cardiotoxicity is a documented concern, PMID 17687157); haematological parameters when combined with chemotherapy |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 94 interactions were identified. Major-level examples include deferiprone, samarium (153Sm) lexidronam, adalimumab and baricitinib. Moderate-level examples include paclitaxel, warfarin, alemtuzumab, azathioprine and palifermin.
- **Cardiotoxicity**: The linked literature describes trastuzumab-related cardiotoxicity and questions the assumption that it is fully reversible.

For label warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A large completed Phase 3 randomized trial (3270 patients) and multiple RCTs support trastuzumab in HER2-positive breast cancer, including HR-positive disease, and the use is already within approved indications. The prediction is clinically valid only when HER2 overexpression or amplification is confirmed; PR status alone does not predict benefit.

**To proceed, the following is needed:**
- Mandatory HER2 testing with an accurate, validated assay before treatment
- Retrieval of the SmPC warnings and contraindications, which were not available in the data compiled
- Detailed mechanism-of-action data from DrugBank
- A cardiac monitoring plan, particularly with anthracycline-containing regimens

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the drug record, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dazublys added as a quotation | Added a sourced section | [Dazublys — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dazublys-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

