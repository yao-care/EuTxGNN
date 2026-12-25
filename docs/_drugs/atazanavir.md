---
layout: default
title: Atazanavir
parent: AI Predictions (L5)
nav_order: 66
evidence_level: L5
indication_count: 4
monitor_inn: "Atazanavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-12-25
description: "Atazanavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV-1 infection in adults and paediatric patients aged 6 years and ol…"
---

# Atazanavir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Atazanavir: From HIV-1 Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Atazanavir is an HIV protease inhibitor, which has been authorized in the EU (current status: see the Quick Overview and the table under EU Market Information) for treating HIV-1 infection in combination with low-dose ritonavir and other antiretrovirals.
The TxGNN model predicts it may be relevant to **simian immunodeficiency virus (SIV) infection**, but there are **0 clinical trials** and only **1 publication** (a non-human primate study of combination antiretroviral therapy, not of atazanavir itself) on this topic.
This is an animal-model disease rather than a human clinical indication, so the evidence is weak.

<!-- review:begin eu-lic-20261201e-atazanavir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "authorized in the EU for treating" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-atazanavir-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV-1 infection in adults and paediatric patients aged 6 years and older (with low-dose ritonavir and other antiretrovirals) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 4) |
| Number of Authorizations | 4 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for atazanavir: "Atazanavir is an HIV-1 antiretroviral drug. […] Atazanavir (ATV) is an azapeptide HIV-1 protease inhibitor (PI). The compound selectively inhibits the virus-specific processing of viral Gag and Gag-Pol polyproteins in HIV-1-infected cells, thus preventing formation of mature virions." ([DailyMed: Reyataz (atazanavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=165cff62-b284-4a27-a65d-9ec8a5bfcdd8), label version 2024-12-05; accessed 2026-11-19.) Based on general knowledge, atazanavir is an HIV-1 protease inhibitor that blocks cleavage of the Gag-Pol polyprotein, which prevents the formation of mature virus particles.

SIV is a lentivirus closely related to HIV-1 and encodes a homologous aspartyl protease, so activity against SIV protease is biologically plausible. The high prediction score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

However, SIV infection is not a human disease. It is mainly used as a non-human primate model for studying HIV. The one publication found describes SIV-infected macaques given highly active antiretroviral therapy (a multi-drug regimen, not specifically atazanavir). It does not directly test atazanavir against SIV infection, so it does not provide direct support. The other predicted indications (feline AIDS, a rare neurodevelopmental disorder, and an obsolete familial hyperlipidemia term) have no supporting studies and no plausible mechanistic link, and are likely TxGNN model (deep learning) artifacts.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20497048](https://pubmed.ncbi.nlm.nih.gov/20497048/) | 2010 | Animal study (non-human primate) | The Journal of Infectious Diseases | In SIV-infected macaques given combination antiretroviral therapy, central nervous system viral replication and inflammation were reduced, but viral DNA persisted. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000494 | Reyataz | atazanavir (as sulfate) | Valid |
| EMEA/H/C/004048 | Atazanavir Viatris | atazanavir (as sulfate) | Valid |
| EMEA/H/C/003904 | Evotaz | cobicistat; atazanavir | Valid |
| EMEA/H/C/004859 | Atazanavir Krka | atazanavir (as sulfate) | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-atazanavir-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Atazanavir Viatris (previously Atazanavir Mylan) (EMA product number EMEA/H/C/004048), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Atazanavir Viatris, co-administered with low dose ritonavir, is indicated for the treatment of HIV-1-infected adults and paediatric patients 6 years of age and older in combination with other antiretroviral medicinal products (see section 4.2).
> Based on available virological and clinical data from adult patients, no benefit is expected in patients with strains resistant to multiple protease inhibitors (≥ 4 PI mutations).

Source: [Atazanavir Viatris (previously Atazanavir Mylan) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atazanavir-viatris-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004048; product information updated 24/09/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-atazanavir-1 -->

## Safety Considerations

**Relations recorded in the knowledge graph (not label text):** The knowledge graph lists the following conditions as contraindication relations for atazanavir. These have not been verified against the label: liver failure, liver disease, gallbladder disease, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, chronic hepatitis B and C virus infection, hemophilia, hyperbilirubinemia (including hereditary forms and Gilbert syndrome), nephrolithiasis, acute urate nephropathy, atrioventricular block, and lactic acidosis.

**Drug Interactions:** The interaction search found 100 interacting drugs in total. Examples with a **Major** rating include:
- Acid-reducing agents: famotidine, ranitidine, rabeprazole, omeprazole
- Corticosteroids: triamcinolone, budesonide
- Loperamide

Examples with a **Moderate** rating include acarbose, hydrocortisone, betamethasone, metformin, pioglitazone, alogliptin, albiglutide, alosetron, aprepitant, aluminum hydroxide, calcium carbonate, and acetohexamide.

Please refer to the SmPC for the full warnings, contraindications, and interaction guidance.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication is an animal-model infection, not a human disease. The only publication does not test atazanavir directly, so the evidence level is L5. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Studies that directly test atazanavir against SIV protease or in SIV-infected animals
- Mechanism of action data for atazanavir
- Warnings and contraindications from the EU product information (SmPC)
- Clarification of whether a veterinary or preclinical research use is intended, as there is no human repurposing target here

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data for atazanavir is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Reyataz (atazanavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=165cff62-b284-4a27-a65d-9ec8a5bfcdd8) |
| 2026-12-01 | "authorized in the EU for treating" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Atazanavir Viatris (previously Atazanavir Mylan) added as a quotation | Added a sourced section | [Atazanavir Viatris (previously Atazanavir Mylan) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atazanavir-viatris-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

