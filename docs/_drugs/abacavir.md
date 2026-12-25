---
layout: default
title: Abacavir
parent: AI Predictions (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Abacavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infection…"
monitor_inn: "Abacavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Abacavir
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

## Abacavir: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Abacavir is a nucleoside reverse transcriptase inhibitor, originally used in combination antiretroviral therapy for HIV infection.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus (SIV) infection**, but only **1 publication** (a 2004 in vitro susceptibility study) and **no clinical trials** support this. SIV infection occurs in non-human primates and is not a human clinical indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection, as part of antiretroviral combination therapy in adults, adolescents and children |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 4) |
| Number of Authorizations | 4 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of abacavir as: Human immunodeficiency virus type 1 reverse transcriptase inhibitor ([ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288), CC BY-SA 3.0; accessed 2026-12-01.) Abacavir is known to be an NRTI active against HIV-1 reverse transcriptase, and its efficacy in HIV infection is established. SIV is a closely related lentivirus with a similar reverse transcriptase, so activity is mechanistically plausible.

The only supporting study is a 2004 laboratory paper. It tested 16 approved anti-HIV drugs and one experimental drug against HIV-2, SIV and SHIV strains. This is early, in vitro evidence. It does not show that abacavir works in a living host.

SIV infection occurs in non-human primates, so the translational value is mainly as a preclinical model, not as a new treatment for patients. The high TxGNN score therefore mostly reflects how biologically close SIV is to HIV.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro susceptibility study | Antiviral Therapy | Tested the activity of approved anti-HIV-1 drugs, including abacavir, against HIV-2, SIV and SHIV strains. Aimed to guide treatment and post-exposure prophylaxis choices. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000252 | Ziagen | abacavir | Valid |
| EMEA/H/C/000338 | Trizivir | abacavir (as sulfate); lamivudine; zidovudine | Withdrawn |
| EMEA/H/C/000581 | Kivexa | abacavir; lamivudine | Valid |
| EMEA/H/C/002754 | Triumeq | dolutegravir sodium; lamivudine; abacavir (as sulfate) | Valid |

<!-- licenses:end -->

The approved indication text also states that HLA-B*5701 screening must be performed before starting treatment. Abacavir must not be used in patients known to carry this allele.

---

<!-- review:begin eu-lsmpc-20261225-abacavir-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ziagen (EMA product number EMEA/H/C/000252), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Ziagen is indicated in antiretroviral combination therapy for the treatment of Human Immunodeficiency Virus (HIV) infection in adults, adolescents and children (see sections 4.4 and 5.1).
> The demonstration of the benefit of Ziagen is mainly based on results of studies performed with a twice daily regimen, in treatment-naïve adult patients on combination therapy (see section 5.1).

Source: [Ziagen — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ziagen-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000252; product information updated 19/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-abacavir-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (drug-disease links in the TxGNN knowledge graph, not label text): liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, kidney disease, pancreatitis, gallbladder disease, lactic acidosis, neutropenia, agranulocytosis, anemia (including macrocytic anemia), hypertriglyceridemia, obesity disorders, myopathy and other muscle diseases (including myositis and dermatomyositis), familial periodic paralysis, and pyoureter.
- **Drug interactions**: 93 interacting drugs were found. Two are rated Moderate: naltrexone and orlistat. The rest have no severity rating, including metformin, morphine, prednisone, hydrocortisone, omeprazole, pantoprazole, lansoprazole, vancomycin, amphotericin B and sulfasalazine.
- **Label warnings and contraindications**: not available in the data compiled for this report. Please refer to the SmPC for the full safety profile. The HLA-B*5701 hypersensitivity requirement noted above is the key known safeguard.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence for SIV infection is a single in vitro study, with no clinical trials. SIV is a non-human primate infection, so it is not a meaningful new indication for patients.

<!-- review:begin eu-lic-20261106-abacavir-2 -->

> **Review correction (2026-11-24)**: Originally stated: "SIV is a non-human primate infection, so it is not a meaningful new indication for patients. The EU authorization for the reference product is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-abacavir-2 -->

**To proceed, the following is needed:**
- Treat this as a preclinical or model-use question only, with in vivo data in a primate model if it is pursued.
- Detailed mechanism of action data (MOA).
- EU label warnings and contraindications from the SmPC.

<!-- review:begin eu-lic-20261031-abacavir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "EU label warnings and contraindications from the SmPC. / Clarification of current EU availability of abacavir products, since the only record found is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-abacavir-1 -->

For reference, two other predictions for this drug have stronger support, but both fall within or near the approved HIV indication. **Congenital HIV** has a completed Phase 3 trial (NCT00102960, n=377), and **AIDS related complex** has a completed Phase 2 study (NCT00002364, n=40). If the goal is practical value, these are better candidates to review than SIV infection.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of current EU availability of abacavir products, since the only record found is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The EU authorization for the reference product is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ziagen added as a quotation | Added a sourced section | [Ziagen — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ziagen-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

