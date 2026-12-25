---
layout: default
title: Doravirine
parent: AI Predictions (L5)
nav_order: 197
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Doravirine: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV-1 infection in adults and adolescents aged 12 years and older wei…"
monitor_inn: "Doravirine"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Doravirine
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

## Doravirine: From HIV-1 Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Doravirine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) originally used, in combination with other antiretrovirals, to treat HIV-1 infection.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but there are **no registered clinical trials** and only **1 indirect publication** (about a different drug), so the evidence is very limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV-1 infection in adults and adolescents aged 12 years and older weighing at least 35 kg, without past or present evidence of resistance to the NNRTI class (in combination with other antiretrovirals) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for doravirine: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), label version 2026-07-09; accessed 2026-11-19.) Based on known information, doravirine belongs to the NNRTI class, which inhibits HIV-1 reverse transcriptase. Its efficacy in HIV-1 infection forms the basis of its original approval.

Simian immunodeficiency virus (SIV) is a close lentiviral relative of HIV, so a conceptual link exists. However, the link is weak for three reasons:

- SIV is a non-human primate model pathogen, not a human clinical indication.
- NNRTIs generally have poor activity against HIV-2 and SIV, which are naturally resistant.
- The only supporting paper concerns islatravir, a nucleoside reverse transcriptase translocation inhibitor, not doravirine. It provides only indirect context.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31658118](https://pubmed.ncbi.nlm.nih.gov/31658118/) | 2020 | Review | Current Opinion in HIV and AIDS | Discusses the potential role of islatravir, a novel reverse transcriptase translocation inhibitor, in treating and preventing HIV-1 infection. It does not address doravirine. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004747 | Pifeltro | doravirine | Valid |
| EMEA/H/C/004746 | Delstrigo | doravirine; lamivudine; tenofovir disoproxil fumarate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-doravirine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Pifeltro (EMA product number EMEA/H/C/004747), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Pifeltro is indicated, in combination with other antiretroviral medicinal products, for the treatment of adults, and adolescents aged 12 years and older weighing at least 35 kg infected with human immunodeficiency virus type 1 (HIV-1) without past or present evidence of resistance to the non- nucleoside reverse transcriptase inhibitors (NNRTI) class (see sections 4.4 and 5.1).

Source: [Pifeltro — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pifeltro-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004747; product information updated 19/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-doravirine-1 -->

## Safety Considerations

- **Drug Interactions**: 59 interactions were identified in the interaction databases. Examples include:
  - **Major**: dexamethasone and lumacaftor.
  - **Moderate**: glycerol phenylbutyrate, metreleptin, troglitazone, deferasirox, praziquantel and griseofulvin.
  - **Minor**: aprepitant, cimetidine, clarithromycin, clotrimazole, miconazole, cobicistat, ticagrelor, ivacaftor, zafirlukast, chloramphenicol, erythromycin and fluconazole.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone. SIV is an animal-model pathogen rather than a human indication, NNRTIs are naturally poorly active against SIV, and the single paper concerns a different drug.

<!-- review:begin eu-lic-20261106-doravirine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "SIV is an animal-model pathogen rather than a human indication, NNRTIs are naturally poorly active against SIV, and the single paper concerns a different drug. In addition, the only EU authorization on record is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-doravirine-1 -->

**To proceed, the following is needed:**
- Preclinical (in vitro or primate model) data on doravirine activity against SIV
- Detailed mechanism of action data
- Confirmation of the current regulatory status of Pifeltro in the EU
- Warnings and contraindications from the SmPC to support a safety review
- Review of the major drug interactions (dexamethasone, lumacaftor) for any future use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization on record is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Pifeltro added as a quotation | Added a sourced section | [Pifeltro — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/pifeltro-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

