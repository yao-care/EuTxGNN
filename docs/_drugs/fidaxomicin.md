---
layout: default
title: Fidaxomicin
parent: AI Predictions (L5)
nav_order: 260
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Fidaxomicin: predicted new indication Staphylococcal scalded skin syndrome (evidence level L5). Approved use: Treatment of Clostridioides difficile infections (CDI…"
monitor_inn: "Fidaxomicin"
predicted_indications: ["staphylococcal scalded skin syndrome", "bullous impetigo", "inhalational botulism", "impetigo", "toxin-mediated infectious botulism", "vulvovaginal candidiasis", "hordeolum", "staphylococcus aureus pneumonia", "punctate epithelial keratoconjunctivitis"]
---

# Fidaxomicin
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

## Fidaxomicin: From Clostridioides difficile Infection to Staphylococcal Scalded Skin Syndrome
{: .text-alpha }

## One-Sentence Summary

Fidaxomicin is an oral antibacterial originally used to treat *Clostridioides difficile* infection (CDI).
The TxGNN model predicts it may be effective for **staphylococcal scalded skin syndrome**,
but there are currently **no clinical trials** and **no directly relevant publications** supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of *Clostridioides difficile* infections (CDI, also known as C. difficile-associated diarrhoea) in adults and paediatric patients |
| Predicted New Indication | Staphylococcal scalded skin syndrome |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for fidaxomicin: "Fidaxomicin is an antibacterial drug. […] Fidaxomicin is a fermentation product obtained from the Actinomycete Dactylosporangium aurantiacum. Fidaxomicin is a macrolide antibacterial drug that inhibits RNA synthesis by binding to RNA polymerases. Fidaxomicin is bactericidal against C. difficile in vitro, and demonstrates a post-antibiotic effect vs. C. difficile of 6-10 hrs." ([DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb), label version 2024-10-16; accessed 2026-11-19.) Based on known information, fidaxomicin is a narrow-spectrum macrocyclic RNA polymerase inhibitor, mainly active against Gram-positive anaerobes such as *C. difficile*. Its efficacy in CDI is established, and it shows some in vitro activity against *Staphylococcus aureus*, the bacterium behind staphylococcal scalded skin syndrome (SSSS).

The link is weak, however. SSSS is a skin disease driven by exfoliative toxins and needs systemic therapy. Oral fidaxomicin is poorly absorbed and stays almost entirely in the gut, so it is unlikely to reach the skin at therapeutic levels. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it is not a clinically grounded signal.

Other top-ranked predictions are also mostly staphylococcal skin or eye infections (bullous impetigo, impetigo, hordeolum). Several others have no plausible mechanism: inhalational and infectious botulism (toxin-mediated), vulvovaginal candidiasis (fungal), and parasitic skin disease. For *S. aureus* pneumonia, the only literature hit is a general hospital medicine update, not a study of fidaxomicin in this condition. None of these predictions has trial or literature support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no literature directly related to the predicted indication (staphylococcal scalded skin syndrome) is available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002087 | Dificlir | fidaxomicin | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-fidaxomicin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Dificlir (EMA product number EMEA/H/C/002087), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> DIFICLIR film-coated tablets is indicated for the treatment of Clostridioides difficile infections (CDI) also known as C. difficile-associated diarrhoea (CDAD) in adult and paediatric patients with a body weight of at least 12.5 kg (see section 4.2 and 5.1).
> Consideration should be given to official guidelines on the appropriate use of antibacterial agents.

Source: [Dificlir — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dificlir-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002087; product information updated 30/09/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-fidaxomicin-1 -->

## Safety Considerations

- **Drug Interactions**: 79 interactions were identified in the interaction screening. Examples:
  - **Major**: Vibrio cholerae CVD 103-HgR strain live antigen (live vaccine)
  - **Moderate**: alpelisib, apalutamide, binimetinib, picosulfuric acid
  - **Minor**: nifedipine, amiodarone, clarithromycin, erythromycin, cyclosporine, verapamil, diltiazem, among others

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone, with no clinical trials or relevant publications.

<!-- review:begin eu-lic-20261031-fidaxomicin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on the model score alone, with no clinical trials or relevant publications. Oral fidaxomicin has minimal systemic absorption, so it is unlikely to reach skin tissue, and the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-fidaxomicin-1 -->

**To proceed, the following is needed:**
- Mechanism of action data to support the mechanistic-link analysis
- Warnings and contraindications from the EU product information, so safety screening can proceed
- Preclinical data on fidaxomicin activity against toxin-producing *S. aureus* strains
- Feasibility assessment of a topical or systemic formulation that could reach skin tissue
- Comparison with established treatments for SSSS and related staphylococcal skin infections

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Oral fidaxomicin has minimal systemic absorption, so it is unlikely to reach skin tissue, and the only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Dificlir added as a quotation | Added a sourced section | [Dificlir — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/dificlir-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

