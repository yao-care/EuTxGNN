---
layout: default
title: Nitisinone
parent: AI Predictions (L5)
nav_order: 432
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Nitisinone"
predicted_indications: ["renal tubular acidosis", "galactosemia", "serpinopathy with toxic serpin polymerization", "C1 inhibitor deficiency", "glycogen storage disease", "adult polyglucosan body disease", "glycogen storage disease due to glucose-6-phosphatase deficiency", "Griscelli syndrome", "granulomatous disease, chronic, X-linked", "ermine phenotype"]
description: "Nitisinone: predicted new indication Renal tubular acidosis (evidence level L5). Approved use: Hereditary tyrosinemia type 1 (HT 1)Orfadin is indicated for the trea…"
---

# Nitisinone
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

## Nitisinone: Renal tubular acidosis
{: .text-alpha }

## One-Sentence Summary

Nitisinone was originally used to treat hereditary tyrosinemia type 1 (HT-1) and alkaptonuria (AKU).
The TxGNN model predicts it may be effective for **renal tubular acidosis**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hereditary tyrosinemia type 1 (HT 1)Orfadin is indicated for the treatment of adult and paediatric (in any age range) patients with confirmed diagnosis of hereditary tyrosinemia type 1 (HT 1) in combination with dietary restriction of tyrosine and phenylalanine. Alkaptonuria (AKU)Orfadin is indicate |
| Predicted New Indication | Renal tubular acidosis |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 3) |
| Number of Authorizations | 3 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Nitisinone inhibits 4-hydroxyphenylpyruvate dioxygenase (HPPD), an enzyme in the tyrosine breakdown pathway. Blocking it prevents the build-up of toxic downstream metabolites in HT-1. This description relies on the drug's known pharmacology. According to the Mechanism of Action section of the US FDA-approved prescribing information for nitisinone: "Nitisinone is a competitive inhibitor of 4-hydroxyphenyl-pyruvate dioxygenase, an enzyme upstream of fumarylacetoacetate hydrolase (FAH) in the tyrosine catabolic pathway. By inhibiting the normal catabolism of tyrosine in patients with HT-1, nitisinone prevents the accumulation of the catabolic intermediates maleylacetoacetate and fumarylacetoacetate." ([DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526), label version 2026-10-21; accessed 2026-11-19.)

The link to renal tubular acidosis is indirect. Renal tubular dysfunction (Fanconi-type) is a recognized manifestation of HT-1, so treating HT-1 may relieve some kidney tubule problems. However, no direct evidence supports an effect in primary renal tubular acidosis. The very high TxGNN score is a computational prediction only and should not be read as proof of efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for renal tubular acidosis.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000555 | Orfadin | nitisinone | Valid |
| EMEA/H/C/004582 | Nityr | nitisinone | Valid |
| EMEA/H/C/004281 | Nitisinone MDK | nitisinone | Withdrawn |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-nitisinone-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Nityr (EMA product number EMEA/H/C/004582), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hereditary tyrosinemia type 1 (HT-1)
> Nityr is indicated for the treatment of adult and paediatric patients with confirmed diagnosis of hereditary tyrosinemia type 1 (HT-1) in combination with dietary restriction of tyrosine and phenylalanine.

Source: [Nityr — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nityr-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004582; product information updated 05/06/2023; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-nitisinone-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** kidney disease, pyoureter, thrombocytopenia, leukopenia, hypophosphatemia, tyrosinemia. These come from drug-disease contraindication edges in the TxGNN knowledge graph and need confirmation against the official product information. Kidney disease is directly relevant to the predicted indication.
- **Drug Interactions:** 100 interactions were found, and the 20 listed in the data are mostly Moderate (one is Minor). Examples include abiraterone, amiodarone, amlodipine, nifedipine, ibuprofen, pioglitazone, dexamethasone, atazanavir, aprepitant, apalutamide, baricitinib, bexarotene, bicalutamide, isotretinoin, aldesleukin, avatrombopag, amobarbital, abametapir (topical) and ginger. Armodafinil is the Minor one.

Please refer to the SmPC for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no trials or literature, and the mechanistic link is only indirect, through the kidney tubule problems seen in HT-1.

**To proceed, the following is needed:**
- Official product information (warnings and contraindications) from the EMA, which is a blocking gap for safety screening
- Detailed mechanism of action data (for example from DrugBank)
- A literature search specific to renal tubular acidosis or Fanconi-type tubulopathy, to see whether any supportive data exist
- Review of the safety flags for kidney disease, hypophosphatemia and blood cell counts (thrombocytopenia, leukopenia) before any study in a kidney population

<!-- review:begin eu-lic-20261106-nitisinone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A literature search specific to renal tubular acidosis or Fanconi-type tubulopathy, to see whether any supportive data exist / Clarification of why both EU authorizations are cancelled (for example commercial withdrawal versus a safety reason)" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-nitisinone-1 -->

**Other predictions in this analysis:** The remaining top-ranked predictions are galactosemia, serpinopathy with toxic serpin polymerization, C1 inhibitor deficiency, glycogen storage disease, adult polyglucosan body disease, glycogen storage disease due to glucose-6-phosphatase deficiency, Griscelli syndrome, X-linked chronic granulomatous disease and ermine phenotype. All were judged Hold. They have no trials, and the only supporting literature is general reviews of pediatric liver disease, with no mechanistic rationale linking HPPD inhibition to these conditions.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of why both EU authorizations are cancelled (for example commercial withdrawal versus a safety reason)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description relies on the drug's known pharmacology" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Nityr added as a quotation | Added a sourced section | [Nityr — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nityr-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

