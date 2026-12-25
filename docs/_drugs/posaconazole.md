---
layout: default
title: Posaconazole
parent: AI Predictions (L5)
nav_order: 494
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Posaconazole"
predicted_indications: ["pneumocystosis"]
description: "Posaconazole: predicted new indication Pneumocystosis (evidence level L5). Approved use: Noxafil gastro-resistant tablets are indicated for use in the treatme…"
---

# Posaconazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Posaconazole: Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Posaconazole is a triazole antifungal, originally used to treat and prevent invasive fungal infections such as invasive aspergillosis, fusariosis and coccidioidomycosis.
The TxGNN model predicts it may be effective for **pneumocystosis**, but the data compiled for this report contain **no clinical trials of posaconazole** for this condition and only **5 general publications**, none of which tests posaconazole against Pneumocystis. The prediction is therefore not supported by evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Noxafil gastro-resistant tablets are indicated for use in the treatment of the following fungal infections in adults (see sections 4.2 and 5.1): Invasive aspergillosis Noxafil gastro-resistant tablets are indicated for use in the treatment of the following fungal infections in paediatric patients fr |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 4) |
| Number of Authorizations | 4 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for posaconazole: "Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane." ([DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84), label version 2026-02-13; accessed 2026-11-19.) Posaconazole is a triazole antifungal. Triazoles inhibit fungal CYP51 (lanosterol 14-alpha-demethylase) and thereby ergosterol synthesis. Its efficacy in invasive fungal infections is established.

The link to pneumocystosis is weak. *Pneumocystis jirovecii* lacks ergosterol and uses cholesterol-type sterols, so the azole mechanism is not expected to work. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Posaconazole penetrates lung epithelial lining fluid well, but that does not establish anti-Pneumocystis activity.

Other predictions in the top 10 are similarly weak:
- **Vulvovaginal candidiasis** is mechanistically plausible, since Candida species are sensitive to CYP51 inhibition. Evidence is limited to in vitro susceptibility studies, isolate surveys and guidelines, with no posaconazole clinical trials. Oropharyngeal candidiasis is already a labeled use.
- They look like TxGNN model (deep learning) artifacts.

<!-- review:begin eu-lic-20261106-posaconazole-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All three authorizations are valid, so posaconazole is currently marketed with valid authorization in the data compiled for this report." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-posaconazole-1 -->

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | Completed | 602 | Rezafungin versus standard antimicrobial regimen for prevention of invasive fungal disease after allogeneic blood and marrow transplantation. It tests rezafungin (an echinocandin), not posaconazole, so it offers no direct evidence. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Review | The Lancet Infectious Diseases | British Society for Medical Mycology recommendations for diagnosing serious fungal diseases |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Review (guideline) | Zhonghua Jie He He Hu Xi Za Zhi | Chinese guideline on diagnosis and management of invasive pulmonary fungal diseases |
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Review | Swiss Medical Weekly | Overview of invasive candidiasis, aspergillosis, cryptococcosis and Pneumocystis pneumonia. Notes that mould-active posaconazole prophylaxis reduced invasive fungal infections in high-risk haemato-oncology patients. |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | Penetration of anti-infective agents into pulmonary epithelial lining fluid |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Cohort | Transplant Infectious Disease | Infectious complications of acute graft-versus-host disease after liver transplantation |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000610 | Noxafil | posaconazole | Valid |
| EMEA/H/C/005005 | Posaconazole Accord | posaconazole | Valid |
| EMEA/H/C/005028 | Posaconazole AHCL | posaconazole | Valid |
| EMEA/H/C/000611 | Posaconazole SP | posaconazole | Lapsed |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-posaconazole-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Noxafil (EMA product number EMEA/H/C/000610), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Noxafil oral suspension is indicated for use in the treatment of the following fungal infections in adults (see section 5.1):
> - Invasive aspergillosis in patients with disease that is refractory to amphotericin B or itraconazole or in patients who are intolerant of these medicinal products;
> - Fusariosis in patients with disease that is refractory to amphotericin B or in patients who are intolerant of amphotericin B;
> - Chromoblastomycosis and mycetoma in patients with disease that is refractory to itraconazole or in patients who are intolerant of itraconazole;
> - Coccidioidomycosis in patients with disease that is refractory to amphotericin B, itraconazole or fluconazole or in patients who are intolerant of these medicinal products;
> - Oropharyngeal candidiasis: as first-line therapy in patients who have severe disease or are immunocompromised, in whom response to topical therapy is expected to be poor.

Source: [Noxafil — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/noxafil-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000610; product information updated 01/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-posaconazole-1 -->

## Safety Considerations

**Drug Interactions** (100 interactions recorded; examples of the main ones):
- **Major:** loperamide, triamcinolone, budesonide
- **Moderate:** famotidine, ranitidine, cimetidine, omeprazole, rabeprazole, hydrocortisone, dexamethasone, betamethasone, aprepitant, clarithromycin, saxagliptin, bisacodyl, picosulfuric acid, polyethylene glycol (3350 with electrolytes)

Acid-suppressing drugs and corticosteroids appear frequently and should be reviewed in any development plan.

For warnings and contraindications, please refer to the SmPC. The prediction analysis also notes that azoles carry a teratogenic risk, which matters for any developmental or paediatric context.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The pneumocystosis prediction has a high model score but no direct clinical evidence and no sound mechanistic basis, because Pneumocystis lacks ergosterol. The only trial found tests a different drug. 

<!-- review:begin eu-lic-20261106-posaconazole-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Posaconazole is marketed, with 3 of 3 licences valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-posaconazole-2 -->

**To proceed, the following is needed:**
- Mechanism of action data to confirm or refute any anti-Pneumocystis activity
- In vitro or animal evidence of posaconazole activity against *Pneumocystis jirovecii*
- Review of the existing standard of care for Pneumocystis infection and a justification for any role for posaconazole
- Clarification of the current EU regulatory status and the reasons for the cancellations
- SmPC warnings and contraindications for a full safety assessment
- If a repurposing lead is wanted, consider vulvovaginal candidiasis in azole-refractory disease, which is mechanistically more plausible but needs clinical studies. It remains a research question only.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All three authorizations are valid, so posaconazole is currently marketed with valid authorization in the data compiled for this report" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with 3 of 3 licences valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Noxafil added as a quotation | Added a sourced section | [Noxafil — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/noxafil-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

