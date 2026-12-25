---
layout: default
title: Bosentan
parent: Medium Evidence (L3-L4)
nav_order: 100
evidence_level: L4
indication_count: 8
last_modified_at: 2026-12-25
description: "Bosentan: predicted new indication Rheumatoid arthritis (evidence level L4). Approved use: Pulmonary arterial hypertension (WHO functional class III…"
monitor_inn: "Bosentan"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoxanthoma elasticum, forme fruste", "kyphoscoliotic heart disease", "elastoma", "gout", "hypertrichosis (disease)"]
---

# Bosentan
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **8** 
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

## Bosentan: From Pulmonary Arterial Hypertension to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Bosentan was originally approved to treat pulmonary arterial hypertension (PAH) and to reduce new digital ulcers in systemic sclerosis.
The TxGNN model predicts it may be useful for **rheumatoid arthritis**, but there are **no registered clinical trials** and the supporting literature is mainly **animal-model studies** and reviews.
The prediction score is very high (0.9980), but it is not matched by human clinical evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary arterial hypertension (WHO functional class III, with some improvement in class II); reduction of new digital ulcers in systemic sclerosis |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L4 (preclinical and mechanism studies only) |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bosentan: "Bosentan is a specific and competitive antagonist at endothelin receptor types ET A and ET B. Bosentan has a slightly higher affinity for ET A receptors than for ET B receptors. The clinical impact of dual endothelin blockage is unknown." ([DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c), label version 2025-11-17; accessed 2026-11-19.) The literature identifies bosentan as a dual endothelin receptor antagonist, blocking both ETA and ETB receptors.

Endothelin-1 is raised in the plasma and synovial membrane of rheumatoid arthritis patients. It contributes to inflammation, vasoconstriction and new blood vessel formation. In a mouse model of collagen-induced arthritis, bosentan reduced disease severity and was linked to lower TNF-α and other inflammatory mediators (PMID 22249931). In a zymosan-induced arthritis model, blocking endothelin receptors reduced neutrophil accumulation and swelling (PMID 18515326).

These findings give the prediction a plausible biological basis. However, they come from animal models only. The other retrieved papers mostly concern PAH in connective tissue disease rather than rheumatoid arthritis treatment. No human rheumatoid arthritis trial was found.

**Note on other predictions:** The other high-scoring predictions have no trials or literature and look like TxGNN model (deep learning) artifacts.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22249931](https://pubmed.ncbi.nlm.nih.gov/22249931/) | 2012 | Preclinical (mouse) | Inflamm Res | Bosentan ameliorated collagen-induced arthritis; TNF-α drives induction of endothelin system genes |
| [18515326](https://pubmed.ncbi.nlm.nih.gov/18515326/) | 2008 | Preclinical (mouse) | J Leukoc Biol | Endothelin receptor blockade modulated inflammation in zymosan-induced arthritis (LTB4, TNF-α, CXCL-1) |
| [16766656](https://pubmed.ncbi.nlm.nih.gov/16766656/) | 2006 | Preclinical (indirect) | Proc Natl Acad Sci USA | IL-15-induced joint pain sensitization was inhibited by a dual endothelin receptor antagonist |
| [19969421](https://pubmed.ncbi.nlm.nih.gov/19969421/) | 2010 | Preclinical (indirect) | Pain | IL-17 mediates joint pain in antigen-induced arthritis; indirect link only |
| [16218473](https://pubmed.ncbi.nlm.nih.gov/16218473/) | 2005 | Review | Lupus | PAH in connective tissue diseases, including rheumatoid arthritis to a lesser extent |
| [24268012](https://pubmed.ncbi.nlm.nih.gov/24268012/) | 2014 | Review | Rheum Dis Clin North Am | Connective-tissue-disease-associated PAH: poor prognosis, more treatment options available |
| [19487226](https://pubmed.ncbi.nlm.nih.gov/19487226/) | 2009 | Review | Rheumatology (Oxford) | Vasculopathy and PAH in lupus, Sjögren's and vasculitides |
| [20054770](https://pubmed.ncbi.nlm.nih.gov/20054770/) | 2009 | Case report | Kardiol Pol | Child with Eisenmenger syndrome on bosentan who later developed juvenile rheumatoid arthritis; coincidental, not a treatment effect |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000401 | Tracleer | bosentan (as monohydrate) | Valid |
| EMEA/H/C/002644 | Stayveer | bosentan (as monohydrate) | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-bosentan-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Stayveer (EMA product number EMEA/H/C/002644), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of pulmonary arterial hypertension (PAH) to improve exercise capacity and symptoms in patients with WHO functional class III. Efficacy has been shown in:
> - Primary (idiopathic and heritable) pulmonary arterial hypertension
> - Pulmonary arterial hypertension secondary to scleroderma without significant interstitial pulmonary disease
> - Pulmonary arterial hypertension associated with congenital systemic-to-pulmonary shunts and Eisenmenger’s physiology

Source: [Stayveer — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/stayveer-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002644; product information updated 24/10/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-bosentan-1 -->

## Safety Considerations

- **Conditions linked to contraindications in the knowledge graph** (derived from drug-disease relationships, not from label text): liver failure, liver disease, drug-induced liver injury, gallbladder disease, hyperbilirubinemia (including hereditary forms and Gilbert syndrome), thrombocytopenia, anemia (including macrocytic anemia), congestive heart failure, pulmonary edema, and pulmonary veno-occlusive disease.
- **Drug Interactions**: 100 interactions were recorded. The 20 reviewed are all rated Moderate, including:
  - corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone)
  - antidiabetics (pioglitazone, canagliflozin, dapagliflozin, empagliflozin, ertugliflozin, acetohexamide, chlorpropamide)
  - CYP-active drugs (clarithromycin, cimetidine, clotrimazole, metronidazole, aprepitant)
  - others (cisapride, dronabinol, eliglustat, eluxadoline)
- Bosentan is known to carry liver toxicity and embryo-fetal toxicity warnings. Please refer to the SmPC for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The very high model score rests only on animal-model data and indirect reviews. There are no human rheumatoid arthritis trials. The liver and embryo-fetal toxicity profile and the many drug interactions raise the bar for a chronic inflammatory indication.

<!-- review:begin eu-lic-20261106-bosentan-2 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no human rheumatoid arthritis trials, and the EU authorizations are currently cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-bosentan-2 -->

**To proceed, the following is needed:**
- Human proof-of-concept evidence in rheumatoid arthritis (for example, a pilot or Phase 2 trial)
- Confirmation of mechanism-of-action data and the SmPC warnings and contraindications
- A benefit-risk assessment against existing rheumatoid arthritis therapies, including liver monitoring and contraception requirements
- Confirmation of current product availability
- Direct verification of the underlying trials for the systemic sclerosis use, if that on-label indication is pursued separately

<!-- review:begin eu-lic-20261106-bosentan-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Confirmation of current product availability, given the cancelled EU status" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-bosentan-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "given the cancelled EU status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and the EU authorizations are currently cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Stayveer added as a quotation | Added a sourced section | [Stayveer — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/stayveer-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

