---
layout: default
title: Entecavir Monohydrate
parent: AI Predictions (L5)
nav_order: 241
evidence_level: L5
indication_count: 9
drugbank_id: DB00442
monitor_inn: "Entecavir"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
last_modified_at: 2026-12-22
description: "Entecavir Monohydrate: predicted new indication Chronic hepatitis C virus infection (evidence level L5). Approved use: Baraclude is indicated for the treatment of chronic hepatitis B virus…"
---

# Entecavir Monohydrate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Entecavir Monohydrate: Chronic hepatitis C virus infection
{: .text-alpha }

## One-Sentence Summary

Entecavir is a guanosine nucleoside analogue that blocks the polymerase of the hepatitis B virus (HBV).
The TxGNN model predicts it for **chronic hepatitis C virus infection**, with **2 clinical trials** and **19 publications** linked to this prediction.
None of this evidence shows entecavir treating hepatitis C itself. It concerns preventing HBV reactivation in patients infected with both viruses who receive hepatitis C antiviral therapy.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Baraclude is indicated for the treatment of chronic hepatitis B virus (HBV) infection in adults with: compensated liver disease and evidence of active viral replication, persistently elevated serum alanine aminotransferase (ALT) levels and histological evidence of active inflammation and/or fibrosis |
| Predicted New Indication | Chronic hepatitis C virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for entecavir monohydrate: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), label version 2019-11-06; accessed 2026-12-22.) Based on the available pharmacology, entecavir is a guanosine nucleoside analogue. Its active triphosphate form inhibits HBV polymerase, blocking priming, reverse transcription and DNA synthesis.

Entecavir has no known direct activity against the hepatitis C virus (HCV), which is an RNA virus with a different replication machinery. The link to hepatitis C is therefore indirect. The only clinical signal concerns patients infected with both HBV and HCV. When these patients receive direct-acting antivirals (DAAs) against HCV, HBV can reactivate. Entecavir acts on the HBV side of that problem, not on HCV replication. The very high prediction score most likely reflects how closely the two viral hepatitis diseases are related in the model's data, not a true anti-HCV mechanism. The score is a model output and is not evidence of efficacy.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | Prospective study of direct-acting antivirals in HCV/HBV co-infected patients, assessing the incidence and risk factors of HBV reactivation during anti-HCV treatment. Entecavir is not clearly the tested drug. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Not phase-labelled | Unknown | 60 | Randomized, open-label, three-arm trial testing whether a nucleos(t)ide analogue started with DAA therapy prevents HBV reactivation, and whether 24 weeks is better than 12 weeks. The endpoint is HBV reactivation, not HCV cure. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | RCT | Clin Gastroenterol Hepatol | Randomized trial of entecavir to prevent HBV reactivation during DAA treatment of HCV/HBV dual infection. This is the most directly relevant study. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | 66 anti-HCV-positive chronic hepatitis B patients on nucleos(t)ide analogue therapy, examining whether HCV reactivates. |
| [29194858](https://pubmed.ncbi.nlm.nih.gov/29194858/) | 2018 | Not classified | J Viral Hepat | 25 HBV co-infected and 765 resolved-HBV patients on DAA therapy. HBV reactivation and subsequent hepatitis were infrequent. |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | Not classified | Dig Dis | Incidence and clinical course of HBV reactivation in HBsAg- and/or anti-HBc-positive patients treated with DAAs for HCV. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Not classified | J Gastroenterol Hepatol | Investigated the risk of HBV reactivation during DAA therapy of chronic hepatitis C in patients with HBV infection. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Not classified | Expert Opin Pharmacother | Treatment advances for HBV/HCV coinfection, a population at high risk of cirrhosis and liver cancer. |
| [29081251](https://pubmed.ncbi.nlm.nih.gov/29081251/) | 2017 | Not classified | Expert Opin Pharmacother | Update on treatment options for HBV/HCV coinfection, including the shift from interferon to combinations of different drug classes. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Antiviral drugs for hepatitis B and C, including entecavir, and their effects on kidney function. |
| [17033303](https://pubmed.ncbi.nlm.nih.gov/17033303/) | 2002 | Review | Curr Opin Gastroenterol | General overview of viral hepatitis and its treatment. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | Treatment of chronic hepatitis B and C and future prospects. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000623 | Baraclude | Entecavir | Valid |
| EMEA/H/C/004377 | Entecavir Viatris | entecavir monohydrate | Valid |
| EMEA/H/C/004458 | Entecavir Accord | Entecavir | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Entecavir has no recognized anti-HCV activity. The available trials and publications address HBV reactivation in HCV/HBV co-infected patients receiving DAA therapy, not treatment of hepatitis C. No cited study directly tests entecavir against chronic hepatitis C virus infection, so the evidence level is L5 despite the high model score. Hepatitis C is now curable with DAAs, so entecavir offers no clear benefit as an HCV treatment.

**To proceed, the following is needed:**
- Reframe the question as HBV reactivation prophylaxis in HCV/HBV co-infection rather than HCV treatment, and assess it as a separate use.
- Full results and a phase classification for the nucleoside-analogue prophylaxis trial (NCT04405011), and review of the entecavir randomized trial (PMID 34864158).
- Mechanism-of-action data and safety information from the SmPC.

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

