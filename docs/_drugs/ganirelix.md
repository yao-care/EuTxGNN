---
layout: default
title: Ganirelix
parent: AI Predictions (L5)
nav_order: 299
evidence_level: L5
indication_count: 10
drugbank_id: DB06785
monitor_inn: "Ganirelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial male-limited precocious puberty", "persistent fetal circulation syndrome", "aromatase excess syndrome", "centra precocious puberty 1", "familial isolated trichomegaly"]
last_modified_at: 2026-12-25
description: "Ganirelix: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: The prevention of premature luteinising-hormone surges in women under…"
---

# Ganirelix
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

## Ganirelix: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Ganirelix is a GnRH receptor antagonist used in fertility treatment to prevent premature luteinising hormone surges.
The TxGNN model predicts it may be relevant for **hypertrichosis (disease)**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | The prevention of premature luteinising-hormone surges in women undergoing controlled ovarian hyperstimulation for assisted reproduction techniques. In clinical studies, Orgalutran was used with recombinant human follicle-stimulating hormone or corifollitropin alfa, the sustained follicle stimulant. |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Ganirelix blocks the GnRH receptor (GNRHR) and thereby suppresses LH and FSH, which in turn lowers gonadal sex-hormone production. According to the Clinical Pharmacology section of the US FDA-approved prescribing information for ganirelix: "The pulsatile release of GnRH stimulates the synthesis and secretion of luteinizing hormone (LH) and follicle-stimulating hormone (FSH). The frequency of LH pulses in the mid and late follicular phase is approximately 1 pulse per hour. […] Ganirelix acetate acts by competitively blocking the GnRH receptors on the pituitary gonadotroph and subsequent transduction pathway." ([DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1), label version 2026-10-16; accessed 2026-11-19.)

A theoretical link to androgen-dependent hair growth exists, because lowering gonadal androgens could in principle influence hair growth. However, most forms of hypertrichosis are not driven by gonadotropins, and hypertrichosis differs from hirsutism, which is the androgen-dependent condition. The high TxGNN score is a model-based prediction. No clinical trials or publications support it, so the mechanistic argument remains weak and speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000274 | Orgalutran | ganirelix | Valid |
| EMEA/H/C/005641 | Ganirelix Gedeon Richter | ganirelix acetate | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ganirelix-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ganirelix Gedeon Richter (EMA product number EMEA/H/C/005641), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Ganirelix Gedeon Richter is indicated for the prevention of premature luteinising hormone (LH) surges in women undergoing controlled ovarian hyperstimulation (COH) for assisted reproduction techniques (ART).
> In clinical studies ganirelix was used with recombinant human follicle stimulating hormone (FSH) or corifollitropin alfa, the sustained follicle stimulant.

Source: [Ganirelix Gedeon Richter — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ganirelix-gedeon-richter-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005641; product information updated 11/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ganirelix-1 -->

## Safety Considerations

- **Drug Interactions**: Seven interaction records were compiled. Six are rated Moderate and involve other agents acting on the reproductive hormone axis: gonadorelin, human chorionic gonadotropin, menotropins, triptorelin, follitropin and urofollitropin. The seventh is a pharmacology record for the GnRH receptor target and carries no severity rating.

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score of 0.9998. No clinical trials or publications address hypertrichosis, and the mechanism is weak because most hypertrichosis is not gonadotropin-driven. The evidence level is therefore L5.

**To proceed, the following is needed:**
- Any preclinical or clinical study that directly examines ganirelix in hypertrichosis
- A clearer mechanistic rationale, including which hypertrichosis subtypes could plausibly respond to gonadotropin suppression
- Warnings and contraindications taken from the SmPC, and a safety assessment for a non-fertility population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data beyond this receptor-level pharmacology are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ganirelix Gedeon Richter added as a quotation | Added a sourced section | [Ganirelix Gedeon Richter — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ganirelix-gedeon-richter-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

