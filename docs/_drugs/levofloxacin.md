---
layout: default
title: Levofloxacin
parent: AI Predictions (L5)
nav_order: 366
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Levofloxacin: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). Approved use: Management of chronic pulmonary infections due to Pseudomonas aerugin…"
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
---

# Levofloxacin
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

## Levofloxacin: From Chronic Pseudomonas Lung Infection in Cystic Fibrosis to Punctate Epithelial Keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Levofloxacin is a fluoroquinolone antibiotic. Its EU-authorized product, Quinsair, was indicated for chronic pulmonary *Pseudomonas aeruginosa* infection in adults with cystic fibrosis.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**, but **no clinical trials** and only **1 loosely related publication** exist, and that publication does not support the prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Management of chronic pulmonary infections due to *Pseudomonas aeruginosa* in adult patients with cystic fibrosis |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for levofloxacin: "Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination." ([DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5), label version 2026-11-05; accessed 2026-11-19.) Levofloxacin belongs to the fluoroquinolone class, which generally acts by inhibiting bacterial DNA gyrase and topoisomerase IV. It has proven antibacterial activity in its original indication, a bacterial lung infection.

The link to the new indication is weak. Punctate epithelial keratoconjunctivitis is an inflammatory or infectious condition of the eye surface with many possible causes. A topical fluoroquinolone could in theory help if a bacterial infection were involved. However, the only retrieved paper concerns a microsporidial outbreak, and microsporidia are not susceptible to fluoroquinolones. The high TxGNN score is a prediction from the TxGNN model (deep learning), with no supporting mechanistic or clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | Outbreak report | American Journal of Ophthalmology | Outbreak of microsporidial keratoconjunctivitis linked to swimming pool water contamination in Taiwan. It does not support levofloxacin efficacy, because microsporidia are not susceptible to fluoroquinolones. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002789 | Quinsair | levofloxacin | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-levofloxacin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Quinsair (EMA product number EMEA/H/C/002789), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Quinsair is indicated for the management of chronic pulmonary infections due to Pseudomonas aeruginosa in adult patients with cystic fibrosis (CF, see section 5.1).
> Consideration should be given to official guidance on the appropriate use of antibacterial medicinal products.

Source: [Quinsair — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/quinsair-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002789; product information updated 09/04/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-levofloxacin-1 -->

## Safety Considerations

- **Safety signals from the knowledge graph (not label text):** The TxGNN knowledge graph links levofloxacin to contraindication-type relationships with the following groups of conditions:
  - Cardiac: long QT syndrome (including familial), torsades de pointes, myocardial ischemia, coronary artery disease.
  - Neurological and neuromuscular: epilepsy, peripheral neuropathy, myasthenia gravis, neuromuscular junction disease.
  - Tendon and muscle: tendinitis, periarthritis, rhabdomyolysis.
  - Liver: liver disease, drug-induced liver injury.
  - Kidney: impaired renal function.
  - Metabolic: diabetes mellitus, diabetic ketoacidosis, potassium deficiency.
  - Blood: thrombocytopenia, leukopenia, anemia, pancytopenia.
  - Gastrointestinal: *Clostridium difficile* colitis.
- **Drug interactions:** The interaction database lists 100 interacting drugs. Examples include **Major** interactions with tramadol and hydrocortisone. Many **Moderate** interactions include metformin, pioglitazone, ibuprofen, ketorolac, famotidine, salbutamol, formoterol and adenosine. **Minor** interactions include paclitaxel and aldesleukin.

Label warnings and contraindications were not available. Please refer to the SmPC for authoritative safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone. The single retrieved paper concerns a pathogen that fluoroquinolones do not treat, and no trials exist.

<!-- review:begin eu-lic-20261031-levofloxacin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The single retrieved paper concerns a pathogen that fluoroquinolones do not treat, and no trials exist. The only EU authorization is cancelled, and the systemic safety profile raises concerns for any new use." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-levofloxacin-1 -->

**To proceed, the following is needed:**
- Evidence that bacterial pathogens susceptible to levofloxacin cause punctate epithelial keratoconjunctivitis, such as microbiological or ophthalmic clinical studies
- Mechanism of action data and a clear rationale for an ophthalmic route
- Label warnings and contraindications from the SmPC
- A review of other predicted indications that have stronger evidence, such as infection prophylaxis in myeloma (Phase 3 TEAMM trial) and plague (animal-model data), which may be better candidates for further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled, and the systemic safety profile raises concerns for any new use" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Quinsair added as a quotation | Added a sourced section | [Quinsair — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/quinsair-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

