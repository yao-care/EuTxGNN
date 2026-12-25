---
layout: default
title: Tipranavir
parent: AI Predictions (L5)
nav_order: 617
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Tipranavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV-1 infection in highly pretreated adults and adolescents aged 12 y…"
monitor_inn: "Tipranavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
---

# Tipranavir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Tipranavir: From HIV-1 Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Tipranavir is a non-peptidic HIV-1 protease inhibitor, originally used (together with low-dose ritonavir) to treat HIV-1 infection in highly pretreated patients whose virus is resistant to multiple protease inhibitors.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but **no clinical trials and no publications** currently support this prediction. The prediction rests on model output only, and the disease is an animal-model condition rather than a human indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV-1 infection in highly pretreated adults and adolescents aged 12 years and older with virus resistant to multiple protease inhibitors (used with low-dose ritonavir) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tipranavir as: Human immunodeficiency virus type 1 protease inhibitor ([ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, tipranavir is a non-peptidic HIV-1 protease inhibitor. Its efficacy in HIV-1 infection is supported by two phase III studies in highly pretreated adults and one phase II study in adolescents.

Simian immunodeficiency virus (SIV) is a closely related lentivirus with a homologous protease, so activity is biologically plausible. However, SIV infection is a disease of nonhuman primates, used as an animal model, and is not a human clinical indication. The very high TxGNN score most likely reflects how close the term sits to the approved HIV indication in the disease ontology rather than independent evidence.

Other top-ranked predictions are of similar or lower value:
- **Feline acquired immunodeficiency syndrome** (score 0.9999): a veterinary condition. The feline virus protease differs from HIV-1 protease in substrate specificity and inhibitor sensitivity, so cross-activity is uncertain.
- **Obsolete familial combined hyperlipidemia**: protease inhibitors tend to raise triglycerides and cholesterol, so the drug would be expected to worsen this condition. The prediction is likely spurious.
- **Neurodevelopmental disorder, prostate fibroma, Brenner tumor and benign reproductive neoplasms**: no plausible mechanistic link was identified. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000631 | Aptivus | tipranavir | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-tipranavir-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Aptivus (EMA product number EMEA/H/C/000631), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Aptivus, co-administered with low dose ritonavir, is indicated for combination antiretroviral treatment of HIV-1 infection in highly pre-treated adults and adolescents 12 years of age or older who have a Body Surface Area (BSA) of ≥ 1.3 m2 or weight ≥ 36 kg and with virus resistant to multiple protease inhibitors. Aptivus should only be used as part of an active combination antiretroviral regimen in patients with no other therapeutic options.

Source: [Aptivus — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/aptivus-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000631; product information updated 23/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-tipranavir-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (derived from drug-disease relationships in the TxGNN knowledge graph, not from label text): liver failure, liver disease, hepatitis, chronic hepatitis B and C virus infection, gallbladder disease, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, blood coagulation disease, hemophilia, hypertriglyceridemia, hyperbilirubinemia (including Gilbert syndrome), injury, brain neoplasm, and intracranial hemorrhage.
- **Drug Interactions**: 100 interactions were found in the interaction database. The following are examples from the 20 retrieved:
  - **Major**: acetylsalicylic acid, eluxadoline
  - **Moderate**: antidiabetic agents (metformin, pioglitazone, acarbose, alogliptin, linagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide, albiglutide, dulaglutide), dexamethasone, clarithromycin, loperamide, eliglustat, cholic acid, magnesium oxide, topical metronidazole

Please refer to the SmPC for the label warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or literature (Evidence Level L5). SIV infection is an animal-model disease with no human indication.

<!-- review:begin eu-lic-20261031-tipranavir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "SIV infection is an animal-model disease with no human indication. In addition, the only EU authorization has been cancelled, and the drug carries significant hepatic and bleeding safety concerns." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-tipranavir-1 -->

**To proceed, the following is needed:**
- Retrieval and review of the SmPC warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for tipranavir
- Preclinical or literature evidence of tipranavir activity against SIV, if the animal-model direction is of interest
- Confirmation of the current regulatory and availability status in the EU

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization has been cancelled, and the drug carries significant hepatic and bleeding safety concerns" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Aptivus added as a quotation | Added a sourced section | [Aptivus — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/aptivus-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

