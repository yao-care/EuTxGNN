---
layout: default
title: Fosaprepitant
parent: AI Predictions (L5)
nav_order: 272
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Fosaprepitant: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Prevention of nausea and vomiting associated with highly and moderate…"
monitor_inn: "Fosaprepitant"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "pneumocystosis", "leprosy", "Cryptococcal meningitis", "multiple endocrine neoplasia", "intracranial abscess", "retinitis", "Plasmodium falciparum malaria", "echinococcus granulosus infectious disease", "hyperargininemia"]
---

# Fosaprepitant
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

## Fosaprepitant: From Chemotherapy-Induced Nausea and Vomiting to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fosaprepitant was originally used to prevent nausea and vomiting caused by highly and moderately emetogenic cancer chemotherapy.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**,
but currently **0 clinical trials** and **0 publications** support this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention of nausea and vomiting associated with highly and moderately emetogenic cancer chemotherapy in adults and paediatric patients aged 6 months and older (given as part of a combination therapy) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosaprepitant: "Fosaprepitant is a prodrug of aprepitant and accordingly, its antiemetic effects are attributable to aprepitant. Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK-1) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors, the targets of existing therapies for chemotherapy-induced nausea and vomiting (CINV)." ([DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169), label version 2026-07-29; accessed 2026-11-19.) Fosaprepitant is known to be a prodrug of aprepitant, a neurokinin-1 (NK1) receptor antagonist, and its efficacy in chemotherapy-induced nausea and vomiting is established. This is general pharmacological knowledge, not part of the compiled data.

The link to the predicted indication is weak. NSIAD arises from gain-of-function mutations in the vasopressin V2 receptor (AVPR2), and no established pathway connects NK1 receptor blockade to V2 receptor signalling. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and it is not backed by clinical or literature evidence. Until a mechanistic hypothesis and supporting data exist, this prediction should be treated as a computational lead only.

Other predicted indications in the model output (pneumocystosis, leprosy, cryptococcal meningitis, multiple endocrine neoplasia, intracranial abscess, Plasmodium falciparum malaria, echinococcosis, hyperargininemia) also lack any clinical or literature support. The only one with any supporting publication is retinitis (rank 7), where a single preclinical mouse study reports that fosaprepitant blocks UVR-B-induced NK1 receptor expression in ocular tissues. That evidence is indirect, since it concerns UV-induced ocular damage rather than retinitis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for nephrogenic syndrome of inappropriate antidiuresis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000743 | Ivemend | fosaprepitant | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-fosaprepitant-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ivemend (EMA product number EMEA/H/C/000743), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Prevention of nausea and vomiting associated with highly and moderately emetogenic cancer chemotherapy in adults and paediatric patients aged 6 months and older.
> IVEMEND 150 mg is given as part of a combination therapy (see section 4.2).

Source: [Ivemend — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ivemend-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000743; product information updated 01/12/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-fosaprepitant-1 -->

## Safety Considerations

- **Contraindications (from knowledge graph, not label text)**: The TxGNN knowledge graph lists a drug-disease contraindication edge with **liver failure**.
- **Drug Interactions**: 100 interactions were found in the DDI query. Those listed in the data are mostly of Moderate severity. Two are **Major**:
  - **Eliglustat**
  - **Naloxegol**

  Moderate-level examples include corticosteroids (dexamethasone, hydrocortisone, betamethasone, budesonide, triamcinolone), proton pump inhibitors (rabeprazole, lansoprazole), clarithromycin, cimetidine, miconazole, and several antidiabetic agents (pioglitazone, saxagliptin, glimepiride, nateglinide).

Label warnings and contraindications were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications (evidence level L5), and no plausible mechanistic link between NK1 antagonism and the vasopressin V2 receptor pathway has been identified.

<!-- review:begin eu-lic-20261031-fosaprepitant-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction has no supporting trials or publications (evidence level L5), and no plausible mechanistic link between NK1 antagonism and the vasopressin V2 receptor pathway has been identified. The only EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-fosaprepitant-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (DrugBank) and a testable hypothesis connecting NK1 signalling to NSIAD
- Preclinical or case-level evidence in NSIAD or related V2 receptor models
- SmPC warnings and contraindications to complete safety screening
- Review of liver-failure contraindication and the Major interactions (eliglustat, naloxegol) if any development is considered
- Clarification of the current EU regulatory status

<!-- review:begin eu-lic-20261106-fosaprepitant-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the current EU regulatory status, given the cancelled authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-fosaprepitant-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "given the cancelled authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ivemend added as a quotation | Added a sourced section | [Ivemend — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ivemend-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

