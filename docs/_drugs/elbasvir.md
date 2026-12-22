---
layout: default
title: Elbasvir
parent: AI Predictions (L5)
nav_order: 214
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
monitor_inn: "Elbasvir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Elbasvir: predicted new indication Hepatitis B virus infection (evidence level L5). In the EU: 1 EMA central authorisation (1 valid)"
---

# Elbasvir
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

## Elbasvir: Hepatitis B virus infection
{: .text-alpha }

## One-Sentence Summary

Elbasvir is a hepatitis C virus (HCV) NS5A inhibitor used as part of a fixed-dose combination with grazoprevir.
The TxGNN model predicts it may be effective for **hepatitis B virus infection**, but no study tests elbasvir in hepatitis B.
The data compiled for this report contain **2 clinical trials** and **20 publications** linked to this prediction, all of which concern hepatitis C or general viral hepatitis, so the evidence level is **L5**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hepatitis B virus infection |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of elbasvir as: Nonstructural protein 5A inhibitor ([ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514), CC BY-SA 3.0; accessed 2026-11-19.) Elbasvir is known as an HCV NS5A inhibitor, and it is used together with the NS3/4A protease inhibitor grazoprevir.

A direct mechanistic link to hepatitis B is not established. Hepatitis B virus has no NS5A homolog, so the target of elbasvir has no counterpart in this virus. The high TxGNN score probably reflects network proximity to other hepatitis viruses rather than a biological rationale.

Both linked trials enrolled HCV patients, not HBV patients. The literature is mostly HCV reviews and real-world HCV reports, with no HBV-specific efficacy data for elbasvir. This prediction should therefore be treated as a hypothesis only.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02940496](https://clinicaltrials.gov/study/NCT02940496) | Phase 2 | Completed | 15 | Pembrolizumab as second-line therapy in advanced hepatocellular carcinoma, in HCV-positive and HCV-negative patients. Elbasvir is not studied and there is no HBV endpoint. |
| [NCT02115321](https://clinicaltrials.gov/study/NCT02115321) | Phase 2/3 | Completed | 40 | Grazoprevir + elbasvir in chronic HCV with advanced cirrhosis (Child-Pugh B). Addresses HCV, not HBV. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34902265](https://pubmed.ncbi.nlm.nih.gov/34902265/) | 2022 | Cohort (phase 4, single-arm) | Antimicrob Agents Chemother | Grazoprevir/elbasvir for 12 weeks in genotype 1b HCV in liver or kidney transplant recipients. HCV only. |
| [32039536](https://pubmed.ncbi.nlm.nih.gov/32039536/) | 2020 | Real-world study | J Viral Hepat | Real-world elbasvir/grazoprevir in Taiwan, focused on liver and renal adverse effects in HCV. |
| [32306039](https://pubmed.ncbi.nlm.nih.gov/32306039/) | 2020 | Clinical study | J Antimicrob Chemother | Grazoprevir/elbasvir for recently acquired HCV in men who have sex with men. |
| [29077864](https://pubmed.ncbi.nlm.nih.gov/29077864/) | 2018 | Randomized study | Clin Infect Dis | Retreatment with sofosbuvir + grazoprevir/elbasvir + ribavirin after failure of prior HCV regimens. |
| [25529080](https://pubmed.ncbi.nlm.nih.gov/25529080/) | 2015 | Review | Liver Int | Viral hepatitis: towards eradication of HCV and a cure for HBV. General background, no elbasvir data. |
| [26904396](https://pubmed.ncbi.nlm.nih.gov/26904396/) | 2016 | Review | Acta Pharm Sin B | Overview of direct-acting anti-HCV agents. |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Review | Clin Pharmacokinet | Pharmacokinetic and pharmacodynamic considerations of HCV therapies, including elbasvir/grazoprevir. |
| [41734217](https://pubmed.ncbi.nlm.nih.gov/41734217/) | 2025 | Retrospective evaluation | Klin Mikrobiol Infekc Lek | Antiviral treatment of chronic hepatitis B and C in children in Ostrava. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004126 | Zepatier | elbasvir; grazoprevir | Valid |

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 15 interacting drugs are recorded. One is rated Major: **ozanimod**. The remaining 14 are rated Moderate, including warfarin, dicoumarol, betrixaban, lusutrombopag, alpelisib, binimetinib, ivosidenib, talazoparib, elagolix, griseofulvin, aminoglutethimide, metreleptin, somatrem and somatotropin.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study tests elbasvir in hepatitis B, and the mechanistic link is not established because HBV lacks an NS5A homolog. The prediction rests on the model score alone, so the evidence level is L5.

**To proceed, the following is needed:**
- Preclinical (in vitro) antiviral data for elbasvir against HBV
- Detailed mechanism of action data
- Warnings and contraindications from the SmPC, to complete the safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The product's only EU authorization is cancelled" | No longer present after the report was regenerated (2026-11-12: the report was regenerated in 2026-11 and no longer contains this statement; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514) |
| 2026-12-22 | "Detailed mechanism of action data are not available in the data compiled for this report, so this description relies on the known drug class" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514) |
| 2026-12-22 | "Detailed mechanism of action data are not available in the data compiled for this report, so this description relies on the known drug class" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

