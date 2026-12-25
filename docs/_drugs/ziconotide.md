---
layout: default
title: Ziconotide
parent: Medium Evidence (L3-L4)
nav_order: 682
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-25
description: "Ziconotide: predicted new indication Migraine disorder (evidence level L4). Approved use: Treatment of severe…"
monitor_inn: "Ziconotide"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "obesity disorder", "transient ischemic attack (disease)", "open-angle glaucoma", "obsolete neurogenic bladder (disease)", "primary hereditary glaucoma", "preeclampsia"]
---

# Ziconotide
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **9** 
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

## Ziconotide: From Severe Chronic Pain to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Ziconotide is an intrathecal analgesic originally used for severe, chronic pain in patients who require intrathecal (IT) analgesia.
The TxGNN model predicts it may be effective for **migraine disorder**,
but currently there are **0 registered clinical trials** and only **1 case report** directly supporting this direction (plus 2 related publications under the closely related migraine-susceptibility entry).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of severe, chronic pain in patients who require intrathecal (IT) analgesia |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L4 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Ziconotide is a selective N-type (Cav2.2) voltage-gated calcium channel blocker. By blocking these channels on primary nociceptive afferents, it reduces the release of pain-related neurotransmitters such as substance P, CGRP and glutamate. This description is drawn from the mechanistic analysis of the prediction itself. According to the Mechanism of Action section of the US FDA-approved prescribing information for ziconotide: "Ziconotide binds to N-type calcium channels located on the primary nociceptive (A-δ and C) afferent nerves in the superficial layers (Rexed laminae I and II) of the dorsal horn in the spinal cord. Although the mechanism of action of ziconotide has not been established in humans, results in animals suggest that its binding blocks N-type calcium channels, which leads to a blockade of excitatory neurotransmitter release from the primary afferent nerve terminals and antinociception." ([DailyMed: Prialt (ziconotide acetate) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57376a5b-4530-9018-e063-6394a90a9afe), label version 2026-09-15; accessed 2026-11-19.)

CGRP-mediated trigeminovascular signalling is central to migraine. Since ziconotide dampens the same kind of nociceptive neurotransmission that underlies its approved use in severe chronic pain, a mechanistic link to migraine is plausible.

The clinical support is thin. It consists of a single case report of chronic migraine resolving with intrathecal ziconotide and a 2022 discussion article proposing the approach. Practical feasibility is also limited by the need for intrathecal delivery, a narrow therapeutic index and neuropsychiatric adverse effects.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26392785](https://pubmed.ncbi.nlm.nih.gov/26392785/) | 2015 | Case report | Journal of Pain Research | Chronic migraine headaches resolved with intrathecal ziconotide in a reported patient |
| [35505713](https://pubmed.ncbi.nlm.nih.gov/35505713/) | 2022 | Review / case-based discussion | Cureus | Proposes intrathecal ziconotide as an option for chronic migraine refractory to conventional treatment (listed under the related migraine-susceptibility entry) |
| [41628204](https://pubmed.ncbi.nlm.nih.gov/41628204/) | 2026 | Review | Pain Physician | Narrative review of neuromodulation devices for chronic pain; indirect relevance (listed under the related migraine-susceptibility entry) |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000551 | Prialt | ziconotide | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-ziconotide-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Prialt (EMA product number EMEA/H/C/000551), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Prialt is indicated for the treatment of severe, chronic pain in adults who require intrathecal (IT) analgesia.

Source: [Prialt — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/prialt-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000551; product information updated 15/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ziconotide-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug–disease links in the TxGNN knowledge graph, not label text): psychotic disorder, schizophreniform disorder, mental disorder, schizoaffective disorder, and blood coagulation disease.
- **Drug Interactions**: 48 interactions were identified, all of those listed being Moderate in level. Main examples include opioids (morphine, codeine, hydrocodone, opium, diphenoxylate, difenoxin), antihistamines (promethazine, chlorpheniramine, cetirizine, brompheniramine, carbinoxamine, clemastine, azelastine nasal), cannabinoids (dronabinol, nabilone), ethanol, metoclopramide, dextromethorphan and sibutramine. Many of these involve additive central nervous system depression.
- Neuropsychiatric adverse effects and a narrow therapeutic index were noted in the prediction analysis.

Please also refer to the SmPC for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic link between N-type calcium channel blockade and migraine is plausible, but support is limited to a case report and hypothesis-generating articles with no controlled trials. The intrathecal route, narrow therapeutic index and neuropsychiatric risks (with knowledge-graph contraindication signals for psychiatric disorders) make the benefit-risk balance hard to justify without stronger evidence. It remains a research question rather than a candidate for development.

<!-- review:begin eu-lic-20261106-ziconotide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The EU authorization has been cancelled, and the intrathecal route, narrow therapeutic index and neuropsychiatric risks (with knowledge-graph contraindication signals for psychiatric disorders) make the benefit-risk balance hard to justify without stronger evidence." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-ziconotide-1 -->

**To proceed, the following is needed:**
- Controlled or prospective clinical data (at least a well-designed Phase 2 study) in refractory chronic migraine
- Mechanism of action data confirmed from a primary drug database
- Safety information from the SmPC (warnings and contraindications), particularly psychiatric risk
- An assessment of route feasibility and of whether a currently authorized product is available in the EU

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "he EU authorization has been cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-20 | "Formal mechanism of action data were not available in the data compiled for this report, so this description is drawn from the mechanistic analysis of the prediction itself" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Prialt (ziconotide acetate) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57376a5b-4530-9018-e063-6394a90a9afe) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Prialt added as a quotation | Added a sourced section | [Prialt — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/prialt-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

