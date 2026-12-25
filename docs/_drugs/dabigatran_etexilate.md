---
layout: default
title: Dabigatran Etexilate
parent: AI Predictions (L5)
nav_order: 164
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Dabigatran Etexilate: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Primary prevention of venous thromboembolic events in adults after el…"
monitor_inn: "dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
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

## Dabigatran Etexilate: From Venous Thromboembolism Prevention to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Dabigatran etexilate (Pradaxa) is an oral anticoagulant originally used to prevent venous thromboembolism and stroke in atrial fibrillation.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**,
but there are currently **0 clinical trials** and only **1 loosely related publication** (a drug-interaction study of a different compound), so the prediction rests on the computational score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Primary prevention of venous thromboembolic events in adults after elective total hip or knee replacement surgery; prevention of stroke and systemic embolism in non-valvular atrial fibrillation; treatment and prevention of recurrence of DVT and PE |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dabigatran etexilate: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), label version 2026-11-02; accessed 2026-11-19.) Based on general knowledge, dabigatran etexilate is a prodrug of dabigatran, a direct thrombin inhibitor. Its efficacy in preventing and treating thromboembolic disease is established.

No direct mechanistic link to sclerosing cholangitis has been established. A role for coagulation or fibrosis-related pathways in cholestatic liver disease is speculative. The one linked paper (PMID 36906733) concerns drug-interaction pharmacology of a different compound (cilofexor, an FXR agonist) and does not address dabigatran efficacy in this disease. The high TxGNN score (0.9982) is a computational prediction only and should be treated as a hypothesis, not as evidence.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | Pharmacology / drug-interaction study | Clinical Pharmacokinetics | Evaluates cytochrome P450 and transporter-mediated drug-drug interactions of cilofexor, an FXR agonist in development for NASH and primary sclerosing cholangitis. It does not study dabigatran and offers no efficacy evidence for this indication. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000829 | Pradaxa | dabigatran etexilate mesilate | Valid |
| EMEA/H/C/005639 | Dabigatran Etexilate Accord | dabigatran etexilate mesilate | Valid |
| EMEA/H/C/005922 | Dabigatran etexilate Teva | dabigatran etexilate mesilate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-dabigatran_etexilate-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dabigatran Etexilate Accord (EMA product number EMEA/H/C/005639), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Primary prevention of venous thromboembolic events (VTE) in adult patients who have undergone elective total hip replacement surgery or total knee replacement surgery.
> Treatment of VTE and prevention of recurrent VTE in paediatric patients from the time the child is able to swallow soft food to less than 18 years of age.

Source: [Dabigatran Etexilate Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dabigatran-etexilate-accord-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005639; product information updated 22/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-dabigatran_etexilate-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: The TxGNN knowledge graph lists contraindication links with blood coagulation disease, anemia, macrocytic anemia, and intracerebral hemorrhage. These are consistent with the bleeding risk expected of an anticoagulant and should be verified against the official product information.

Please refer to the SmPC for the full warnings, contraindications, and drug interaction information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials, no direct literature, and no established mechanistic link. The only supporting element is the model score. Moreover, an anticoagulant carries bleeding risk that would need careful justification in patients with cholestatic liver disease.

<!-- review:begin eu-lic-20261201s-dabigatran_etexilate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Moreover, the drug is currently marketed in this country with 3 valid licences out of 3, and an anticoagulant carries bleeding risk that would need careful justification in patients with cholestatic liver disease." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-dabigatran_etexilate-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a plausible biological rationale linking thrombin inhibition to sclerosing cholangitis
- Preclinical or observational studies in cholestatic or biliary disease models or patients
- Official warnings and contraindications from the product information, so a safety screening can be completed
- Confirmation of the current regulatory status (see the Quick Overview and the table under EU Market Information)

<!-- review:begin eu-lic-20261201s-dabigatran_etexilate-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Confirmation of the current regulatory status: the drug is marketed, with 3 valid licences out of 3" Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-dabigatran_etexilate-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-01 | “marketed with 3 valid licences out of 3, and bleeding risk” → bleeding risk only | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “marketed, 3 valid licences out of 3” → pointer to Quick Overview and table | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dabigatran Etexilate Accord added as a quotation | Added a sourced section | [Dabigatran Etexilate Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dabigatran-etexilate-accord-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

