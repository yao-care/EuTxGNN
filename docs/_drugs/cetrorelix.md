---
layout: default
title: Cetrorelix
parent: AI Predictions (L5)
nav_order: 143
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Cetrorelix: predicted new indication hypertrichosis (evidence level L5). Approved use: Prevention of premature ovulation in patients undergoing controlled o…"
monitor_inn: "Cetrorelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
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

## Cetrorelix: From Controlled Ovarian Stimulation to hypertrichosis
{: .text-alpha }

## One-Sentence Summary

Cetrorelix is a GnRH receptor antagonist, originally used to prevent premature ovulation in women undergoing controlled ovarian stimulation for assisted reproduction.
The TxGNN model predicts it may be effective for **hypertrichosis**, but this is a model-only prediction, with **0 clinical trials** and **0 publications** supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention of premature ovulation in patients undergoing controlled ovarian stimulation, followed by oocyte pick-up and assisted-reproductive techniques |
| Predicted New Indication | Hypertrichosis |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Cetrorelix blocks the GnRH receptor (GNRHR) in the pituitary. This suppresses LH and FSH release and, in turn, gonadal sex steroids. In its approved use, this prevents premature LH surges during ovarian stimulation. According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cetrorelix: "GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge." ([DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79), label version 2025-09-22; accessed 2026-11-19.) The receptor target is well documented.

The link to hypertrichosis is weak. Suppressing androgens could plausibly affect androgen-dependent hair growth (hirsutism). Hypertrichosis, however, is generally androgen-independent, so GnRH antagonism is not expected to address its cause. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions are mostly congenital or structural conditions with no plausible GnRH link, such as Ambras syndrome, hair shaft abnormalities, Dandy-Walker syndrome and persistent fetal circulation. Two predictions are more biologically plausible and are best treated as research questions:
- **Central precocious puberty** (score 0.9929): early activation of the hypothalamic-pituitary-gonadal axis, which a GnRH antagonist could directly suppress. GnRH agonists are the current standard of care. Cetrorelix's short-acting formulation and the lack of pediatric data limit practicality.
- **Familial male-limited precocious puberty** (score 0.9955): caused by activating LHCGR mutations downstream of the pituitary, so GnRH antagonism alone is not expected to work.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000233 | Cetrotide | cetrorelix (as acetate) | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-cetrorelix-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Cetrotide (EMA product number EMEA/H/C/000233), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Prevention of premature ovulation in patients undergoing a controlled ovarian stimulation, followed by oocyte pick-up and assisted reproductive techniques.
> In clinical trials Cetrotide was used with human menopausal gonadotropin (HMG), however, limited experience with recombinant follicle-stimulating hormone (FSH) suggested similar efficacy.

Source: [Cetrotide — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cetrotide-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000233; product information updated 27/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cetrorelix-1 -->

## Safety Considerations

Pharmacology data identify the GnRH1 receptor (GNRHR) as the target of cetrorelix. No interaction data with other drugs were available.

Please refer to the SmPC for safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no trials or publications, and the mechanistic link between GnRH antagonism and hypertrichosis is weak. The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information.

<!-- review:begin eu-lic-20261201s-cetrorelix-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Cetrorelix is marketed in this country, with 1 valid licence of 1." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-cetrorelix-1 -->

**To proceed, the following is needed:**
- Detailed mechanism-of-action data
- Product label warnings and contraindications from the SmPC
- A literature and trial search for hypertrichosis and androgen-related hair disorders
- If a research question is pursued, prioritize central precocious puberty, with a pediatric safety and formulation assessment
- Clarification of any route or formulation requirements

<!-- review:begin eu-lic-20261106-cetrorelix-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the cancelled EU authorization status and any route or formulation requirements" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cetrorelix-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "the cancelled EU authorization status and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-01 | “marketed, 1 valid licence of 1” → pointer to Quick Overview and table | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Cetrotide added as a quotation | Added a sourced section | [Cetrotide — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/cetrotide-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

