---
layout: default
title: Glecaprevir
parent: AI Predictions (L5)
nav_order: 286
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
monitor_inn: "Glecaprevir"
predicted_indications: ["HIV infectious disease", "hepatitis B virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Glecaprevir: predicted new indication HIV infectious disease (evidence level L5). In the EU: 1 EMA central authorisation (1 valid)"
---

# Glecaprevir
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

## Glecaprevir: HIV infectious disease
{: .text-alpha }

## One-Sentence Summary

Glecaprevir is a hepatitis C virus (HCV) protease inhibitor used in the glecaprevir/pibrentasvir combination.
The TxGNN model lists **HIV infectious disease** as its top prediction, but the studies found concern HCV treatment in people who also have HIV, not treatment of HIV itself.
Evidence for HIV as a treatment target is at **Level L5 (model prediction only)**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of glecaprevir as: Hepatitis C virus serine protease, NS3/NS4A inhibitor ([ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363), CC BY-SA 3.0; accessed 2026-11-19.) It is known to be an inhibitor of the HCV NS3/4A protease, and it is used together with pibrentasvir, an NS5A inhibitor.

HIV uses a different protease and a different replication strategy from HCV, so direct anti-HIV activity is not expected. The high score most likely reflects shared features among antiviral drugs and the frequent co-occurrence of HIV and HCV in the same patients. The trials found enrol people with both infections, and in them glecaprevir/pibrentasvir treats the hepatitis C component. This is not evidence that the drug treats HIV.

## Clinical Trial Evidence

The trials below involve HCV treatment, with or without HIV co-infection. None tests glecaprevir as a treatment for HIV infection.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02738138](https://clinicaltrials.gov/study/NCT02738138) | Phase 3 | Completed | 153 | EXPEDITION-2: efficacy and safety of glecaprevir/pibrentasvir for HCV in adults with HIV-1 co-infection |
| [NCT03222583](https://clinicaltrials.gov/study/NCT03222583) | Phase 3 | Completed | 546 | Placebo-controlled HCV study in non-cirrhotic Asian adults, with or without HIV co-infection |
| [NCT03235349](https://clinicaltrials.gov/study/NCT03235349) | Phase 3 | Completed | 160 | HCV study in Asian adults with compensated cirrhosis, with or without HIV co-infection |
| [NCT02634008](https://clinicaltrials.gov/study/NCT02634008) | Phase 3 | Completed | 83 | Pilot of direct-acting antivirals for recently acquired HCV, with or without HIV co-infection |
| [NCT04042740](https://clinicaltrials.gov/study/NCT04042740) | Phase 2 | Completed | 45 | PURGE-C: 4-week glecaprevir/pibrentasvir for acute HCV, with or without HIV-1 co-infection |
| [NCT03823911](https://clinicaltrials.gov/study/NCT03823911) | Phase 4 | Completed | 87 | Cardiovascular risk after HCV cure in people with HIV and HCV |
| [NCT07040319](https://clinicaltrials.gov/study/NCT07040319) | Phase 1/2 | Recruiting | 30 | Pharmacokinetics and safety of glecaprevir/pibrentasvir started in pregnancy, with or without HIV |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37671831](https://pubmed.ncbi.nlm.nih.gov/37671831/) | 2023 | Cohort | J Antimicrob Chemother | Real-world response to glecaprevir/pibrentasvir in HIV/HCV-coinfected patients (HCV outcome) |
| [39697370](https://pubmed.ncbi.nlm.nih.gov/39697370/) | 2024 | Observational | Clin Exp Hepatol | Glecaprevir/pibrentasvir effectiveness in HIV/HCV patients on bictegravir/emtricitabine/tenofovir alafenamide |
| [38293756](https://pubmed.ncbi.nlm.nih.gov/38293756/) | 2024 | Systematic review | Liver Int | Efficacy and safety of direct-acting antivirals in children and adolescents with HCV |
| [30499343](https://pubmed.ncbi.nlm.nih.gov/30499343/) | 2019 | Review | Future Microbiol | Overview of glecaprevir/pibrentasvir for chronic HCV |
| [41311021](https://pubmed.ncbi.nlm.nih.gov/41311021/) | 2026 | Review | Curr Opin HIV AIDS | Recently acquired HCV infection in people with HIV |
| [29595065](https://pubmed.ncbi.nlm.nih.gov/29595065/) | 2018 | Review | Expert Opin Pharmacother | Protease inhibitor therapy for HCV, including HIV co-infection |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004430 | Maviret | glecaprevir; pibrentasvir | Valid |

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 57 interacting drugs were recorded. Major-level interactions include rosuvastatin, simvastatin and edoxaban. Moderate-level interactions include dexamethasone, esomeprazole, omeprazole, cobicistat, apixaban, betrixaban, deferasirox and lusutrombopag.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The studies found treat hepatitis C in people who also have HIV. They do not study HIV infection as a treatment target, and glecaprevir has no established anti-HIV activity. The evidence level is L5 and the high TxGNN score is not supported by direct evidence.

**To proceed, the following is needed:**
- Laboratory data showing whether glecaprevir has any antiviral activity against HIV
- Mechanism of action data linking glecaprevir to an HIV target
- Review of the full SmPC warnings and contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the EU market status, since the only authorization is listed as cancelled" | No longer present after the report was regenerated (2026-11-12: the report was regenerated in 2026-11 and no longer contains this statement; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available for glecaprevir in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |
| 2026-12-22 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |
| 2026-12-22 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

